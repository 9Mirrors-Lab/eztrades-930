// Pull the Deep Backtesting trade list from the open Strategy Tester (List of trades tab) via CDP.
// Usage: node pull-deep-trades.mjs out.json
import { writeFileSync } from 'node:fs';
const { evaluate } = await import('/Users/m4/Develop/tradingview-mcp/src/connection.js');
const expr = `(() => { const els=[...document.querySelectorAll('*')].filter(e=>e.offsetParent && e.childNodes.length && [...e.childNodes].some(n=>n.nodeType===3 && /^\\d+$/.test(n.textContent.trim()))); for (const row of els){ const fk=Object.keys(row).find(k=>k.startsWith('__reactFiber')); if(!fk) continue; let f=row[fk]; for(let i=0;i<12 && f;i++){ const p=f.memoizedProps; if(p && Array.isArray(p.items) && p.items.length && p.items[0].kind==='trade'){ return JSON.stringify(p.items.map(it=>{const t=it.values.position.trade; return [t.entry.id, t.entry.price, t.entry.time, t.exit.id, t.exit.price, t.exit.time, t.quantity, t.profit.value, t.runup.value, t.drawdown.value];})); } f=f.return; } } return '[]'; })()`;
const res = await evaluate(expr);
const rows = JSON.parse(res);
writeFileSync(process.argv[2], JSON.stringify(rows));
console.log(rows.length, 'trades ->', process.argv[2]);
process.exit(0);
