// Push a local .pine file into the TradingView Desktop Pine editor (CDP :9222),
// reusing tradingview-mcp's own setSource. Compile afterwards with pine_smart_compile.
// Usage: node push-source.mjs DTE_Detectors_ETH.pine
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

const file = process.argv[2];
if (!file) {
  console.error('usage: node push-source.mjs <file.pine>');
  process.exit(1);
}
const { setSource } = await import('/Users/m4/Develop/tradingview-mcp/src/core/pine.js');
const res = await setSource({ source: readFileSync(resolve(file), 'utf8') });
console.log(JSON.stringify(res));
process.exit(0);
