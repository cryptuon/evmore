// vue-tsc patches the JavaScript compiler, which TypeScript 7 no longer exports.
require('vue-tsc').run(require.resolve('typescript6/lib/tsc'))
