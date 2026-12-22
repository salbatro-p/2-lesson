import { parse, type MathNode } from 'mathjs';

const functions: Record<string,(x:number)=>number> = {
  sin:Math.sin, cos:Math.cos, tan:Math.tan, exp:Math.exp,
  log:Math.log, ln:Math.log, sqrt:Math.sqrt, abs:Math.abs,
  asin:Math.asin, acos:Math.acos, atan:Math.atan
};
const allowed = new Set(['+','-','*','/','^']);
type Evaluator = (x:number)=>number;
export function compileSafe(source:string):Evaluator {
  if (!source.trim() || source.length>512) throw Error('Invalid length');
  const root=parse(source);
  let count=0;
  function visit(n:MathNode,depth:number):Evaluator {
    if (++count>128 || depth>24) throw Error('Complexity limit');
    if(n.type==='ConstantNode'){
      const v=(n as unknown as {value:unknown}).value;
      if(typeof v!=='number'||!Number.isFinite(v)) throw Error('Invalid constant');
      return ()=>v;
    }
    if(n.type==='SymbolNode'){
      const name=(n as unknown as {name:string}).name;
      if(name==='x') return x=>x;
      if(name==='pi') return ()=>Math.PI;
      if(name==='e') return ()=>Math.E;
      throw Error('Unknown symbol');
    }
    if(n.type==='ParenthesisNode') return visit((n as unknown as {content:MathNode}).content,depth+1);
    if(n.type==='FunctionNode'){
      const f=n as unknown as {fn:MathNode;args:MathNode[]};
      const name=(f.fn as unknown as {name:string}).name;
      if(f.fn.type!=='SymbolNode'||!Object.hasOwn(functions,name)||f.args.length!==1) throw Error('Forbidden function');
      const arg=visit(f.args[0]!,depth+1);
      return x=>functions[name]!(arg(x));
    }
    if(n.type==='OperatorNode'){
      const o=n as unknown as {op:string;args:MathNode[]};
      if(!allowed.has(o.op)) throw Error('Forbidden operator');
      const a=visit(o.args[0]!,depth+1);
      if(o.args.length===1 && (o.op==='+'||o.op==='-')) return x=>o.op==='-'?-a(x):a(x);
      if(o.args.length!==2) throw Error('Invalid arity');
      const b=visit(o.args[1]!,depth+1);
      return x=>{const u=a(x),v=b(x);switch(o.op){case '+':return u+v;case '-':return u-v;case '*':return u*v;case '/':return u/v;case '^':return Math.pow(u,v);default:throw Error('Forbidden operator');}};
    }
    throw Error('Forbidden AST node');
  }
  const fn=visit(root,0);
  return x=>{const result=fn(x);if(!Number.isFinite(result)) throw Error('Nonfinite result');return result;};
}
export function equivalentAtSamples(a:string,b:string,points:number[],tolerance=1e-7):boolean {
  if(new Set(points).size<8||!points.every(Number.isFinite)||!Number.isFinite(tolerance)||tolerance<=0||tolerance>1e-5)return false;
  try {const f=compileSafe(a),g=compileSafe(b);return points.every(x=>{const u=f(x),v=g(x);return Math.abs(u-v)<=tolerance*Math.max(1,Math.abs(v));});}catch{return false;}
}
