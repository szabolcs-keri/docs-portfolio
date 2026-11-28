const s = require("scule");
for (const x of ["foo2Bar","foo22Bar","a1B","A1b","foo2bAr","v2Api","HTML5Parser","get2ndItem","fooBAR2baz"]) console.log(x, JSON.stringify(s.splitByCase(x)));
console.log("cjs keys", Object.keys(s).length, typeof s.camelCase);
console.log("kebab joiner array", JSON.stringify(s.kebabCase(["a","b"], ".")));
console.log("pascal non-string number", (()=>{try{return JSON.stringify(s.pascalCase(5))}catch(e){return "THROWS "+e.constructor.name+": "+e.message}})());
console.log("trainCase(null)", (()=>{try{return JSON.stringify(s.trainCase(null))}catch(e){return "THROWS "+e.message}})());
console.log("upperFirst(undefined)", JSON.stringify(s.upperFirst(undefined)));
console.log("camelCase('__proto__')", JSON.stringify(s.camelCase("__proto__")));
