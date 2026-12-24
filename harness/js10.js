// Runs a 1995-style HTML page: executes its <SCRIPT>, fills the form's input box, fires the button's onClick.
const fs=require('fs'),vm=require('vm');const h=fs.readFileSync(process.argv[2],'utf8');const inp=fs.readFileSync(0,'utf8');
const src=(h.match(/<SCRIPT[^>]*>([\s\S]*?)<\/SCRIPT>/ig)||[]).map(s=>s.replace(/<\/?SCRIPT[^>]*>/ig,'').replace(/<!--[^\n]*/,'').replace(/\/\/ *-->/,'')).join('\n');
const click=(h.match(/onClick="([^"]*)"/i)||[])[1];
const bare=src.replace(/"(\\.|[^"\\])*"/g,'""').replace(/'(\\.|[^'\\])*'/g,"''").replace(/\/\/.*/g,'');
const bad=[/\bnew (Array|RegExp)\b/,/\bswitch\b/,/\bdo\b/,/===|!==/,/\btry\b/,/\.(split|sort|push|pop|join|slice|splice|concat|replace|match|search|charCodeAt|call|apply|prototype|reverse)\b/,/[=(,]\s*\[/,/[=(,]\s*\{/,/\bfunction\s*\(/,/=>|\blet\b|\bconst\b/,/\btypeof\b/,/\bdelete\b/,/\bin\b(?!.*\))/];
for(const b of bad)if(b.test(bare)){console.log('NOT JAVASCRIPT 1.0: '+b);process.exit(1)}
let doc='';const form={input:{value:inp},output:{value:''}};
const document={forms:{length:1,0:form},write:s=>{doc+=s},writeln:s=>{doc+=s+'\n'}};document.main=form;
const ctx=vm.createContext({document,parseInt,parseFloat,Math,eval:undefined});ctx.window=ctx;
vm.runInContext(src,ctx);
if(click)vm.runInContext('(function(form){'+click.replace(/this\.form/g,"form")+'})',ctx)(form);
process.stdout.write((doc+form.output.value).replace(/<BR>/ig,'\n').replace(/<\/?PRE>/ig,''));
