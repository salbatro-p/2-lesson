import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import katex from 'katex';
import {startRound,settle,remaining} from './taktik';
import {BankSchema,type BankItem} from './bank-schema';
import 'katex/dist/katex.min.css';
import './styles.css';
import './arena.css';
function Formula({value}:{value:string}){return <div className="formula" dangerouslySetInnerHTML={{__html:katex.renderToString(value,{throwOnError:false,trust:false,displayMode:true})}}/>}
function App(){
 const [lang,setLang]=useState<'tr'|'ar'>('tr');
 const [bank,setBank]=useState<BankItem[]>([]);
 const [error,setError]=useState(false);
 const [index,setIndex]=useState(0);
 const [round,setRound]=useState(()=>startRound(Date.now()));
 const [now,setNow]=useState(Date.now());
 useEffect(()=>{if(!bank.length)return;setRound(r=>startRound(Date.now(),r.score,r.streak));const timer=window.setInterval(()=>{const t=Date.now();setNow(t);setRound(r=>settle(r,t,null));},200);return ()=>window.clearInterval(timer);},[bank]);
 useEffect(()=>{fetch(import.meta.env.BASE_URL+'data/bank_preview.json').then(r=>{if(!r.ok)throw Error('bank');return r.json()}).then(v=>setBank(BankSchema.parse(v).filter(i=>i.mode_tags.includes('taktik')))).catch(()=>setError(true));},[]);
 const ar=lang==='ar', q=bank[index];
 return <main className="arena" dir={ar?'rtl':'ltr'}>
 <header><strong>CALCFORGE</strong><div className="langs"><button aria-pressed={!ar} onClick={()=>setLang('tr')}>TR</button><button aria-pressed={ar} onClick={()=>setLang('ar')}>AR</button></div></header>
 <div className="eyebrow">{ar?'نسخة تجريبية':'GELİŞTİRME ÖNİZLEMESİ'}</div>
 <h1>{ar?'عاصفة التكتيك':'Taktik Fırtınası'}</h1>
 <div className="stats"><span>{ar?'السؤال':'Soru'} {index+1}/{bank.length}</span><span>{ar?'النقاط':'Puan'} <b data-testid="score">{round.score}</b></span></div>
 {q&&<div className="stats"><span data-testid="timer">{remaining(round,now)} s</span><span>{ar?'التتابع':'Seri'} {round.streak}</span></div>}
 {error?<p role="alert">{ar?'تعذر تحميل الأسئلة':'Soru bankası yüklenemedi'}</p>:!q?<p>{ar?'جار التحميل':'Yükleniyor…'}</p>:<section className="question">
 <p>{ar?q.prompt_ar:q.prompt_tr}</p><Formula value={q.prompt_latex}/>
 <h2>{ar?'اختر الطريقة':'Yöntemi seç'}</h2>
 <div className="options">{q.method_options.map(o=><button key={o.id} disabled={round.result!==null} onClick={()=>setRound(r=>settle(r,Date.now(),o.id===q.correct_method))} data-testid={'method-'+o.id}>{ar?o.ar:o.tr}</button>)}</div>
 {round.result!==null&&<div role="status" className="feedback"><b>{round.result==='correct'?(ar?'صحيح':'Doğru'):round.result==='timeout'?(ar?'انتهى الوقت':'Süre doldu'):(ar?'غير صحيح':'Yanlış')}</b><p>{ar?q.hints[0]?.ar:q.hints[0]?.tr}</p><button onClick={()=>{setIndex(i=>(i+1)%bank.length);setRound(r=>startRound(Date.now(),r.score,r.streak));setNow(Date.now())}}>{ar?'التالي':'Sonraki'}</button></div>}
 </section>}
 </main>
}
const root=document.getElementById('root');if(!root)throw Error('Missing root');createRoot(root).render(<React.StrictMode><App/></React.StrictMode>);
