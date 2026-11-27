const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const XLSX = require('xlsx');
const html = fs.readFileSync('/home/ubuntu/tcreview-standalone.html', 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(x => x[1]);
const key = 'tcquote-standalone-v1';
function harness(seed) {
  const nodes = new Map();
  function element(id) {
    if (!nodes.has(id)) {
      const listeners = {};
      const classes = new Set();
      nodes.set(id, {
        id, innerHTML: '', textContent: '', value: '', checked: false, style: {},
        classList: { add: x => classes.add(x), remove: x => classes.delete(x), toggle: (x, on) => on ? classes.add(x) : classes.delete(x), contains: x => classes.has(x) },
        scrollIntoView() {},
        addEventListener(name, fn) { (listeners[name] ||= []).push(fn); },
        trigger(name) { (listeners[name] || []).forEach(fn => fn({ target: this })); }
      });
    }
    return nodes.get(id);
  }
  const resultNodes = ['review', 'processes', 'machining-card', 'output'].map(element);
  const store = new Map(seed ? [[key, JSON.stringify(seed)]] : []);
  let exported;
  const context = {
    console, structuredClone, Intl, setTimeout: () => 0, clearTimeout() {},
    document: { getElementById: element, querySelectorAll: query => {
      if (query === '.result') return resultNodes;
      if (query === '[data-bom]') {
        return [...element('bom-body').innerHTML.matchAll(/<input data-bom="([^"]*)" data-field="([^"]*)"[^>]*value="([^"]*)"/g)].map(match => {
          const input = element(`bom:${match[1]}:${match[2]}`);
          input.dataset = { bom: match[1], field: match[2] };
          input.value = match[3];
          return input;
        });
      }
      return [];
    } },
    localStorage: { getItem: k => store.get(k) || null, setItem: (k, v) => store.set(k, v), removeItem: k => store.delete(k) },
    confirm: () => true, location: { reload() {} }, window: { print() {} },
    XLSX: { ...XLSX, writeFile(wb) { exported = wb; } }
  };
  vm.createContext(context);
  vm.runInContext(scripts[1], context);
  vm.runInContext(scripts[2], context);
  return { element, resultNodes, store, getWorkbook: () => exported };
}
const legacy = { partNo: 'TEST-001', model: 'FRAME', annualQty: 600, bomRows: [{ id: 'one', partNo: 'P-001', material: 'SS400', thickness: 10, width: 400, length: 800, qty: 4, weight: 18.5 }], assembly: null, subDrawings: [] };

test('final file remains self-contained and places price after labor content', () => {
  assert.equal(scripts.length, 3);
  assert.doesNotMatch(html, /<script[^>]+\bsrc\s*=|<link[^>]+\bhref\s*=/i);
  const section = html.match(/<section id="processes"[\s\S]*?<\/article>/)[0];
  assert.ok(section.indexOf('labor-table') < section.indexOf('unit-delivery-price'));
  assert.match(section, /예측 대당 납품 가격/);
});
test('old v1 data loads, computes a price, updates rates immediately and exports matching price', () => {
  const h = harness(legacy);
  assert.equal(h.element('part-no').value, 'TEST-001');
  assert.equal(h.element('price-materialRate').value, 1500);
  h.element('calculate').trigger('click');
  const before = h.element('unit-delivery-price').textContent;
  assert.match(before, /[\d,]+ 원\/대/);
  assert.equal(h.resultNodes[1].classList.contains('visible'), true);
  h.element('price-materialRate').value = '3000';
  h.element('price-materialRate').trigger('input');
  const after = h.element('unit-delivery-price').textContent;
  assert.notEqual(before, after);
  h.element('download-xlsx').trigger('click');
  const wb = h.getWorkbook();
  assert.ok(wb.SheetNames.includes('납품 가격'));
  const displayed = Number(after.replace(/[^\d]/g, ''));
  assert.equal(wb.Sheets['납품 가격'].B29.v, displayed);
  assert.equal(wb.Sheets['요약'].B13.v, displayed);
  assert.equal(wb.Sheets['납품 가격'].B11.v, 3000);
  const buffer = XLSX.write(wb, { type: 'buffer', bookType: 'xlsx' });
  const reread = XLSX.read(buffer, { type: 'buffer', cellFormula: true });
  assert.equal(reread.Sheets['납품 가격'].B29.v, displayed);
  assert.equal(reread.Sheets['납품 가격'].B29.f, 'ROUNDUP(B28/1000,0)*1000');
  assert.equal(reread.Sheets['요약'].B13.f, "'납품 가격'!B29");
});
test('customer supplied material, default reset and persisted rate values are connected', () => {
  const h = harness(legacy);
  h.element('calculate').trigger('click');
  h.element('price-include-material').checked = false;
  h.element('price-include-material').trigger('change');
  assert.match(h.element('price-scope').textContent, /고객 사급/);
  h.element('download-xlsx').trigger('click');
  assert.equal(h.getWorkbook().Sheets['납품 가격'].B20.v, 0);
  assert.equal(JSON.parse(h.store.get(key)).pricing.includeMaterial, false);
  h.element('price-reset').trigger('click');
  assert.equal(h.element('price-include-material').checked, true);
  assert.equal(h.element('price-materialRate').value, 1500);
});
test('source changes hide old estimates until recalculation and no-data has no fake price', () => {
  const h = harness(legacy);
  h.element('calculate').trigger('click');
  h.element('annual-qty').value = '1200';
  h.element('annual-qty').trigger('input');
  assert.equal(h.resultNodes[1].classList.contains('visible'), false);
  assert.equal(h.element('unit-delivery-price').textContent, '산정 대기');
  h.element('calculate').trigger('click');
  assert.match(h.element('unit-delivery-price').textContent, /원\/대/);
  h.element('clear-all').trigger('click');
  assert.equal(h.element('price-materialRate').value, 1500);
  h.element('calculate').trigger('click');
  assert.equal(h.element('unit-delivery-price').textContent, '산정 불가');
});
test('new workspace added BOM rows cannot contaminate the default reset state', () => {
  const h = harness();
  h.element('manual-part').value = 'NEW-001';
  h.element('manual-qty').value = '1';
  h.element('manual-weight').value = '100';
  h.element('add-bom').trigger('click');
  h.element('calculate').trigger('click');
  assert.match(h.element('unit-delivery-price').textContent, /원\/대/);
  h.element('clear-all').trigger('click');
  assert.doesNotMatch(h.element('bom-body').innerHTML, /NEW-001/);
  h.element('calculate').trigger('click');
  assert.equal(h.element('unit-delivery-price').textContent, '산정 불가');
});
test('BOM keystrokes invalidate the displayed price before focus leaves the input', () => {
  const h = harness(legacy);
  h.element('calculate').trigger('click');
  const input = h.element('bom:one:weight');
  input.value = '37';
  input.trigger('input');
  assert.equal(h.element('unit-delivery-price').textContent, '산정 대기');
  assert.equal(h.resultNodes[1].classList.contains('visible'), false);
  assert.equal(JSON.parse(h.store.get(key)).bomRows[0].weight, 37);
  // Full-table rerender is deferred until change, preserving the current editing input.
  assert.equal(input.value, '37');
  h.element('calculate').trigger('click');
  h.element('download-xlsx').trigger('click');
  assert.equal(h.getWorkbook().Sheets['납품 가격'].B7.v, 148);
});
