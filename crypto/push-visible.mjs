// Push a local .pine file into the VISIBLE Pine editor (tradingview-mcp's setSource writes editors[0],
// which can be a hidden instance after "Make a copy"). Prints the title shown in the editor header.
// Usage: node push-visible.mjs file.pine
import { readFileSync } from 'node:fs';
const { evaluate } = await import('/Users/m4/Develop/tradingview-mcp/src/connection.js');
const src = JSON.stringify(readFileSync(process.argv[2], 'utf8'));
const res = await evaluate(`(() => {
  const all = [...document.querySelectorAll('.monaco-editor.pine-editor-monaco')];
  const container = all.find(e => e.offsetParent) || all[0];
  let el = container, fk;
  for (let i = 0; i < 20 && el; i++) { fk = Object.keys(el).find(k => k.startsWith('__reactFiber$')); if (fk) break; el = el.parentElement; }
  let cur = el && el[fk];
  for (let d = 0; d < 15 && cur; d++) {
    const v = cur.memoizedProps && cur.memoizedProps.value;
    if (v && v.monacoEnv && v.monacoEnv.editor) {
      const eds = v.monacoEnv.editor.getEditors();
      const vis = eds.filter(e => e.getDomNode() === container || (e.getDomNode() && container.contains(e.getDomNode())) || (e.getDomNode() && e.getDomNode().contains(container)));
      const ed = vis[0] || eds[0];
      ed.setValue(${src});
      return { editors: eds.length, visible: vis.length, lines: ed.getValue().split('\\n').length };
    }
    cur = cur.return;
  }
  return { error: 'monaco not found' };
})()`);
console.log(JSON.stringify(res));
process.exit(0);
