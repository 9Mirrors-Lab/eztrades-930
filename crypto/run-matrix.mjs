// Run a matrix of Deep Backtests for one strategy study and save each trade list.
// Usage: node run-matrix.mjs <studyName> <outDir> '<json: [{tag, symbol, res, inputs:{in_8:"..."}}]>'
import { writeFileSync } from 'node:fs';
const { evaluate } = await import('/Users/m4/Develop/tradingview-mcp/src/connection.js');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const [studyName, outDir, json] = process.argv.slice(2);
const runs = JSON.parse(json);
const read = `(() => { const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent && e.childNodes.length && [...e.childNodes].some(n=>n.nodeType===3 && /^\\d+$/.test(n.textContent.trim()))); for (const row of els){ const fk=Object.keys(row).find(k=>k.startsWith('__reactFiber')); if(!fk) continue; let f=row[fk]; for(let i=0;i<12 && f;i++){ const p=f.memoizedProps; if(p && Array.isArray(p.items) && p.items.length && p.items[0].kind==='trade'){ return JSON.stringify(p.items.map(it=>{const t=it.values.position.trade; return [t.entry.id, t.entry.price, t.entry.time, t.exit.id, t.exit.price, t.exit.time, t.quantity, t.profit.value, t.runup.value, t.drawdown.value];})); } f=f.return; } } return '[]'; })()`;
const click = `(() => { const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent && b.textContent.trim()==='Update report'); if(b){b.click(); return true;} return false; })()`;
for (const r of runs) {
  const before = await evaluate(read);
  await evaluate(`(() => { const c = window.TradingViewApi.activeChart(); c.setSymbol(${JSON.stringify(r.symbol)}); c.setResolution(${JSON.stringify(r.res)}); return 1; })()`);
  await sleep(6000);
  const setRes = await evaluate(`(() => { const c = window.TradingViewApi.activeChart(); const s = c.getAllStudies().find(s => s.name === ${JSON.stringify(studyName)}); if (!s) return 'no study'; const st = c.getStudyById(s.id); const inp = ${JSON.stringify(r.inputs || {})}; st.setInputValues(Object.entries(inp).map(([id, value]) => ({id, value}))); return c.symbol() + ' ' + c.resolution(); })()`);
  // wait for a new, stable trade list
  let prev = null, rows = null;
  for (let i = 0; i < 60; i++) {
    await sleep(8000);
    if (await evaluate(click)) { prev = null; continue; }
    const cur = await evaluate(read);
    if (cur !== '[]' && cur !== before && cur === prev) { rows = cur; break; }
    prev = cur;
  }
  const out = `${outDir}/${r.tag}.json`;
  writeFileSync(out, rows || '[]');
  console.log(r.tag, setRes, rows ? JSON.parse(rows).length + ' trades' : 'TIMEOUT (no new stable report)', '->', out);
}
process.exit(0);
