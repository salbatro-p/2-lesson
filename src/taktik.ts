export const ROUND_MS=20000;
export type Round={deadline:number;result:'correct'|'wrong'|'timeout'|null;score:number;streak:number};
export function startRound(now:number,score=0,streak=0):Round{return {deadline:now+ROUND_MS,result:null,score,streak};}
export function settle(r:Round,now:number,correct:boolean|null):Round{
 if(r.result!==null)return r;
 if(now>=r.deadline)return {...r,result:'timeout',streak:0};
 if(correct===null)return r;
 return {...r,result:correct?'correct':'wrong',score:r.score+(correct?1:0),streak:correct?r.streak+1:0};
}
export function remaining(r:Round,now:number):number{return Math.max(0,Math.ceil((r.deadline-now)/1000));}
