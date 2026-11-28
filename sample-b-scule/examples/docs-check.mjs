import * as s from "scule";
let pass = 0, fail = 0;
const eq = (label, got, exp) => { const ok = JSON.stringify(got) === JSON.stringify(exp); ok ? pass++ : fail++; if (!ok) console.log("FAIL", label, JSON.stringify(got), "!=", JSON.stringify(exp)); };
const t = (label, fn) => { try { return { v: fn() }; } catch (e) { return { err: e.constructor.name + ": " + e.message }; } };
// README table
eq("camel", s.camelCase("foo-bar_baz"), "fooBarBaz"); eq("pascal", s.pascalCase("foo-bar_baz"), "FooBarBaz");
eq("kebab", s.kebabCase("fooBar_Baz"), "foo-bar-baz"); eq("snake", s.snakeCase("foo-barBaz"), "foo_bar_baz");
eq("flat", s.flatCase("foo-barBaz"), "foobarbaz"); eq("train", s.trainCase("content_type"), "Content-Type");
eq("title", s.titleCase("this-IS-aTitle"), "This is a Title"); eq("upperFirst", s.upperFirst("hello world!"), "Hello world!");
eq("split", s.splitByCase("fooBar_baz"), ["foo","Bar","baz"]); eq("isUpper", s.isUppercase("A"), true);
// getting started extras
eq("split space", s.splitByCase("foo bar"), ["foo bar"]); eq("split space sep", s.splitByCase("foo bar", [" "]), ["foo","bar"]);
eq("camel split", s.camelCase("hello world".split(" ")), "helloWorld"); eq("camel arr", s.camelCase(["Hello","World"]), "helloWorld");
eq("title art", s.titleCase("the_art_of_computer_programming"), "the Art of Computer Programming");
eq("camel api", s.camelCase("API_KEY"), "aPIKEY"); eq("camel api n", s.camelCase("API_KEY", {normalize:true}), "apiKey");
// api ref
eq("digits1", s.splitByCase("foo2Bar"), ["foo2","Bar"]); eq("digits2", s.splitByCase("v2Api"), ["v2","Api"]);
eq("digits3", s.splitByCase("HTML5Parser"), ["HTML5","Parser"]); eq("digits4", s.splitByCase("a1B"), ["a1B"]); eq("digits5", s.splitByCase("fooBAR2baz"), ["foo","BAR2baz"]);
eq("lead", s.splitByCase("-foo"), ["","foo"]); eq("dbl", s.splitByCase("foo--bar"), ["foo","","bar"]); eq("kebab dbl", s.kebabCase("foo--bar"), "foo--bar");
eq("umlaut", s.splitByCase("ÄpfelÖl"), ["Äpfel","Öl"]); eq("camel norm", s.camelCase("Foo-BAR", {normalize:true}), "fooBar");
eq("pascal FooBAR", s.pascalCase("FooBAR"), "FooBAR"); eq("pascal norm", s.pascalCase("FooBAR", {normalize:true}), "FooBar"); eq("pascal arr", s.pascalCase(["foo","BAR"]), "FooBAR");
eq("kebab xml", s.kebabCase("XMLHttpRequest"), "xml-http-request"); eq("kebab joiner", s.kebabCase("fooBar","|"), "foo|bar"); eq("kebab arr joiner", s.kebabCase(["a","b"],"."), "a.b");
eq("snake arr", s.snakeCase(["A","b"]), "a_b");
eq("train FooBARb", s.trainCase("FooBARb"), "Foo-BA-Rb"); eq("train www", s.trainCase("WWWAuthenticate"), "WWW-Authenticate");
eq("train www n", s.trainCase("WWWAuthenticate",{normalize:true}), "Www-Authenticate"); eq("train dbl", s.trainCase("foo--bar"), "Foo-Bar");
eq("title arr", s.titleCase(["war","and","peace"]), "War and Peace"); eq("title lotr", s.titleCase("the-lord-of-the-rings"), "the Lord of the Rings");
eq("title HELLO", s.titleCase("HELLO-world"), "HELLO World"); eq("title HELLO n", s.titleCase("HELLO-world",{normalize:true}), "Hello World");
eq("split full", s.splitByCase("fooBar_baz-qux/quux.corge"), ["foo","Bar","baz","qux","quux","corge"]); eq("split xml", s.splitByCase("XMLHttpRequest"), ["XML","Http","Request"]);
eq("split colon", s.splitByCase("a:b",[":"]), ["a","b"]); eq("split ::", s.splitByCase("a::b",["::"]), ["a::b"]); eq("split empty", s.splitByCase(""), []);
eq("split replaces defaults", s.splitByCase("a-b c",[" "]), ["a-b","c"]);
eq("lowerFirst", s.lowerFirst("Hello world!"), "hello world!"); eq("eclair", s.upperFirst("éclair"), "Éclair"); eq("uf empty", s.upperFirst(""), "");
for (const [x, e] of [["A",true],["Ä",true],["a",false],["-",false],["",false],[undefined,false],["1",undefined],["A1",undefined],["AB",true]]) eq("isUpper "+x, s.isUppercase(x), e);
// no-arg / empty
for (const f of ["camelCase","pascalCase","kebabCase","snakeCase","flatCase","trainCase","titleCase"]) { eq(f+"()", s[f](), ""); eq(f+"('')", s[f](""), ""); eq(f+"(null)", t(f,()=>s[f](null)).v, ""); eq(f+"(5)", t(f,()=>s[f](5)).v, ""); }
console.log("upperFirst(5):", JSON.stringify(t("",()=>s.upperFirst(5))));
console.log("lowerFirst(5):", JSON.stringify(t("",()=>s.lowerFirst(5))));
console.log("upperFirst(null):", JSON.stringify(t("",()=>s.upperFirst(null))));
console.log("kebabCase([1,2]):", JSON.stringify(t("",()=>s.kebabCase([1,2]))));
console.log("splitByCase(null):", JSON.stringify(t("",()=>s.splitByCase(null))));
console.log(`PASS ${pass} FAIL ${fail}`);
