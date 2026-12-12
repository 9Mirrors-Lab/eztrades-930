// Refresh the Deep Backtesting report (clicks "Update report" when shown), wait until the trade list
// is stable, then save it. Usage: node deep-run.mjs out.json [minWaitSec]
import { writeFileSync } from 'node:fs';
const { evaluate } = await import('/Users/m4/Develop/tradingview-mcp/src/connection.js');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const click = `(() => { const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent && b.textContent.trim()==='Update report'); if(b){b.click(); return true;} return false; })()`;
const read = `(() => { const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent && e.childNodes.length && [...e.childNodes].some(n=>n.nodeType===3 && /^\\d+$/.test(n.textContent.trim()))); for (const row of els){ const fk=Object.keys(row).find(k=>k.startsWith('__reactFiber')); if(!fk) continue; let f=row[fk]; for(let i=0;i<12 && f;i++){ const p=f.memoizedProps; if(p && Array.isArray(p.items) && p.items.length && p.items[0].kind==='trade'){ return JSON.stringify(p.items.map(it=>{const t=it.values.position.trade; return [t.entry.id, t.entry.price, t.entry.time, t.exit.id, t.exit.price, t.exit.time, t.quantity, t.profit.value, t.runup.value, t.drawdown.value];})); } f=f.return; } } return '[]'; })()`;
const minWait = (+process.argv[3] || 20) * 1000;
await sleep(minWait);
let clicked = false;
for (let i = 0; i < 6; i++) { if (await evaluate(click)) { clicked = true; break; } await sleep(5000); }
let prev = null, rows = [];
for (let i = 0; i < 40; i++) {
  await sleep(10000);
  if (await evaluate(click)) { clicked = true; prev = null; continue; }
  const cur = await evaluate(read);
  if (cur !== '[]' && cur === prev) { rows = JSON.parse(cur); break; }
  prev = cur;
}
writeFileSync(process.argv[2], JSON.stringify(rows));
console.log(rows.length, 'trades', clicked ? '(report updated)' : '(no update button seen)', '->', process.argv[2]);
process.exit(0);
