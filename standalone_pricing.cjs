/* Offline manufacturing cost estimate. Defaults are illustrative, not market quotes. */
(function (root, factory) {
  const pricing = factory();
  if (typeof module === 'object' && module.exports) module.exports = pricing;
  else root.TCQuotePricing = pricing;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  const DEFAULTS = Object.freeze({
    includeMaterial: true,
    materialRate: 1500,
    materialAllowance: 10,
    laborRate: 35000,
    machiningRate: 70000,
    deliveryCost: 10000,
    overheadRate: 15,
    markupRate: 10
  });
  const FIELDS = Object.freeze([
    { key: 'materialRate', label: '재료 단가 (원/kg)', max: 1000000000, step: 100 },
    { key: 'materialAllowance', label: '재료 여유율 (%)', max: 100, step: 1 },
    { key: 'laborRate', label: '일반 작업 단가 (원/h)', max: 1000000000, step: 1000 },
    { key: 'machiningRate', label: '가공 종합 단가 (원/h)', max: 1000000000, step: 1000 },
    { key: 'deliveryCost', label: '납품 운송비 (원/대)', max: 1000000000, step: 1000 },
    { key: 'overheadRate', label: '간접비율 (%)', max: 100, step: 1 },
    { key: 'markupRate', label: '원가 가산 이윤율 (%)', max: 100, step: 1 }
  ]);
  function positive(value) {
    const parsed = Number(String(value ?? '').replace(/,/g, ''));
    return Number.isFinite(parsed) ? Math.max(0, parsed) : 0;
  }
  function normalize(settings) {
    const source = settings && typeof settings === 'object' ? settings : {};
    const result = { ...DEFAULTS, includeMaterial: source.includeMaterial !== false };
    for (const field of FIELDS) {
      result[field.key] = source[field.key] == null
        ? DEFAULTS[field.key]
        : Math.min(field.max, positive(source[field.key]));
    }
    return result;
  }
  function estimate(review, settings, bomRows) {
    const rates = normalize(settings);
    const weight = positive(review?.stats?.weight);
    const labor = review?.labor || {};
    const generalHours = Object.entries(labor)
      .filter(([key]) => key !== 'machining')
      .reduce((sum, [, value]) => sum + positive(value), 0);
    // Machining rate includes operator labor: never charge this time at both rates.
    const machiningHours = positive(labor.machining);
    const hasScope = weight > 0 || generalHours > 0 || machiningHours > 0;
    const material = Math.round(rates.includeMaterial ? weight * rates.materialRate * (1 + rates.materialAllowance / 100) : 0);
    const generalWork = Math.round(generalHours * rates.laborRate);
    const machining = Math.round(machiningHours * rates.machiningRate);
    const delivery = hasScope ? Math.round(rates.deliveryCost) : 0;
    const direct = material + generalWork + machining + delivery;
    const overhead = Math.round(direct * rates.overheadRate / 100);
    const cost = direct + overhead;
    const profit = Math.round(cost * rates.markupRate / 100);
    const unrounded = cost + profit;
    const unitPrice = hasScope ? Math.ceil(unrounded / 1000) * 1000 : null;
    const warnings = [];
    if (!hasScope) warnings.push('BOM 중량이나 공정 공수를 입력하고 검토서를 다시 산정해 주세요.');
    if (hasScope && rates.includeMaterial && weight <= 0) warnings.push('BOM 중량이 없어 재료비가 미반영되었습니다. 현재 가격은 비용 일부만 반영한 추정입니다.');
    if (hasScope && rates.includeMaterial && (bomRows || []).some(row => positive(row.qty) > 0 && positive(row.weight) <= 0)) warnings.push('단중이 없거나 0인 BOM 행이 있습니다. 재료비가 누락될 수 있습니다.');
    if (hasScope && generalHours === 0 && machiningHours === 0) warnings.push('공정 공수가 없어 작업비가 미반영되었습니다.');
    if (hasScope && rates.includeMaterial && rates.materialRate === 0) warnings.push('재료 단가가 0원이므로 재료비가 미반영되었습니다.');
    if (generalHours > 0 && rates.laborRate === 0) warnings.push('일반 작업 단가가 0원이므로 일반 작업비가 미반영되었습니다.');
    if (machiningHours > 0 && rates.machiningRate === 0) warnings.push('가공 단가가 0원이므로 가공비가 미반영되었습니다.');
    return { rates, weight, generalHours, machiningHours, hasScope, material, generalWork, machining, delivery, direct, overhead, cost, profit, unrounded, unitPrice, rounding: unitPrice === null ? 0 : unitPrice - unrounded, warnings };
  }
  function worksheet(XLSX, price, partNo) {
    const p = price, s = p.rates;
    const rows = [
      ['예측 대당 납품 가격 · VAT 별도'],
      ['산정 방식', s.includeMaterial ? '재료 포함 납품' : '고객 사급 재료 제외'],
      ['검토 품번', partNo || '미입력'],
      ['주의', '기본 단가는 예시 가정이며 시장 시세·확정 견적이 아닙니다.'],
      [],
      ['입력 항목', '값', '단위 / 기준'],
      ['BOM 대당 중량', p.weight, 'kg'],
      ['일반 작업 공수', p.generalHours, 'h/대 · 가공 공수 제외'],
      ['가공 공수', p.machiningHours, 'h/대 · 가공+비가공'],
      ['재료 포함 여부', s.includeMaterial ? 1 : 0, '1=포함, 0=고객 사급'],
      ['재료 단가', s.materialRate, '원/kg · 모든 재질에 적용하는 평균 가정'],
      ['재료 여유율', s.materialAllowance, '% · 중량에 가산'],
      ['일반 작업 단가', s.laborRate, '원/h'],
      ['가공 종합 단가', s.machiningRate, '원/h · 작업자·설비사용·소모품 포함 가정'],
      ['납품 운송비', s.deliveryCost, '원/대 · 포장 작업 공수와 별도'],
      ['간접비율', s.overheadRate, '% · 직접비에 가산'],
      ['원가 가산 이윤율', s.markupRate, '% · 총원가에 가산, 매출 이익률 아님'],
      [],
      ['대당 가격 구성', '금액 (원)', '산정 근거'],
      ['재료비', p.material, '중량 × 재료 단가 × (1+재료 여유율)'],
      ['일반 작업비', p.generalWork, '가공 제외 공수 × 일반 작업 단가'],
      ['가공비', p.machining, '가공·비가공 공수 × 가공 종합 단가'],
      ['납품 운송비', p.delivery, '사용자 입력 원/대'],
      ['직접비', p.direct, '재료비+일반 작업비+가공비+운송비'],
      ['간접비', p.overhead, '직접비 × 간접비율'],
      ['총원가', p.cost, '직접비+간접비'],
      ['가산 이윤', p.profit, '총원가 × 원가 가산 이윤율'],
      ['천원 단위 적용 전', p.unrounded, '총원가+가산 이윤'],
      ['예측 대당 납품 가격', p.unitPrice ?? '산정 불가', 'VAT 별도 · 1,000원 단위 올림'],
      ['천원 단위 조정', p.rounding, '납품 가격-단위 적용 전 금액'],
      [],
      ['누락 확인', p.warnings.join(' / ') || '추가 누락 경고 없음'],
      ['범위 한계', '단품 외주·구매품·검사·특수 후처리·신규 설비 투자금은 별도 가산하지 않습니다. 필요 비용은 단가나 간접비에 반영하세요.']
    ];
    const sheet = XLSX.utils.aoa_to_sheet(rows);
    if (p.hasScope) {
      const formulas = {
        B20: ['ROUND(IF(B10=1,B7*B11*(1+B12/100),0),0)', p.material],
        B21: ['ROUND(B8*B13,0)', p.generalWork],
        B22: ['ROUND(B9*B14,0)', p.machining],
        B23: ['ROUND(B15,0)', p.delivery],
        B24: ['SUM(B20:B23)', p.direct],
        B25: ['ROUND(B24*B16/100,0)', p.overhead],
        B26: ['B24+B25', p.cost],
        B27: ['ROUND(B26*B17/100,0)', p.profit],
        B28: ['B26+B27', p.unrounded],
        B29: ['ROUNDUP(B28/1000,0)*1000', p.unitPrice],
        B30: ['B29-B28', p.rounding]
      };
      for (const [address, [formula, value]] of Object.entries(formulas)) sheet[address] = { t: 'n', f: formula, v: value, z: '#,##0' };
    }
    sheet['!cols'] = [{ wch: 30 }, { wch: 27 }, { wch: 68 }];
    return sheet;
  }
  return Object.freeze({ DEFAULTS, FIELDS, normalize, estimate, worksheet });
});
