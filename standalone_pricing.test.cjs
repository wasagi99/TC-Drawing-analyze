const test = require('node:test');
const assert = require('node:assert/strict');
const pricing = require('./standalone_pricing.cjs');
const XLSX = require('xlsx');
const review = { stats: { weight: 100 }, labor: { subFit: 1, manualWeld: 2, machining: 1 } };

test('cost components, markup and thousand-won rounding are consistent', () => {
  const p = pricing.estimate(review);
  assert.equal(p.material, 165000);
  assert.equal(p.generalWork, 105000);
  assert.equal(p.machining, 70000);
  assert.equal(p.direct, 350000);
  assert.equal(p.overhead, 52500);
  assert.equal(p.cost, 402500);
  assert.equal(p.profit, 40250);
  assert.equal(p.unrounded, 442750);
  assert.equal(p.unitPrice, 443000);
  assert.equal(p.rounding, 250);
});
test('machining operator is not charged twice', () => {
  const p = pricing.estimate({ stats: {}, labor: { machining: 2 } }, { includeMaterial: false, overheadRate: 0, markupRate: 0, deliveryCost: 0 });
  assert.equal(p.generalWork, 0);
  assert.equal(p.machining, 140000);
  assert.equal(p.unitPrice, 140000);
});
test('consigned material excludes material and adjusts the whole subtotal', () => {
  const p = pricing.estimate(review, { includeMaterial: false });
  assert.equal(p.material, 0);
  assert.equal(p.direct, 185000);
  assert.equal(p.unitPrice, 235000);
});
test('no scope is not represented as a delivery-only or zero price', () => {
  const p = pricing.estimate({ stats: {}, labor: {} });
  assert.equal(p.unitPrice, null);
  assert.equal(p.delivery, 0);
  assert.equal(p.hasScope, false);
  assert.ok(p.warnings.length);
});
test('missing weights warn about partial prices', () => {
  assert.ok(pricing.estimate({ labor: { manualWeld: 1 } }).warnings.some(x => x.includes('비용 일부')));
  assert.ok(pricing.estimate(review, {}, [{ qty: 1, weight: 0 }]).warnings.some(x => x.includes('단중')));
});
test('zero rates are respected and invalid inputs cannot make negative prices', () => {
  const settings = pricing.normalize({ materialRate: 0, laborRate: -100, overheadRate: 'not number', markupRate: Infinity, materialAllowance: 200 });
  assert.equal(settings.materialRate, 0);
  assert.equal(settings.laborRate, 0);
  assert.equal(settings.overheadRate, 0);
  assert.equal(settings.markupRate, 0);
  assert.equal(settings.materialAllowance, 100);
  assert.ok(pricing.estimate(review, settings).warnings.length);
});
test('XLSX price formulas have the same cached values as the UI', () => {
  const p = pricing.estimate(review);
  const wb = XLSX.utils.book_new();
  XLSX.utils.book_append_sheet(wb, pricing.worksheet(XLSX, p, 'TEST'), '납품 가격');
  const buffer = XLSX.write(wb, { type: 'buffer', bookType: 'xlsx' });
  const sheet = XLSX.read(buffer, { type: 'buffer', cellFormula: true }).Sheets['납품 가격'];
  assert.equal(sheet.B20.f, 'ROUND(IF(B10=1,B7*B11*(1+B12/100),0),0)');
  assert.equal(sheet.B29.f, 'ROUNDUP(B28/1000,0)*1000');
  assert.equal(sheet.B29.v, p.unitPrice);
  assert.equal(sheet.B30.v, p.rounding);
  assert.equal(sheet.B8.v, p.generalHours);
});
test('no-data export keeps an explicit nonnumeric unavailable price', () => {
  const p = pricing.estimate({ stats: {}, labor: {} });
  const s = pricing.worksheet(XLSX, p, 'EMPTY');
  assert.equal(s.B29.v, '산정 불가');
  assert.equal(s.B29.f, undefined);
});
