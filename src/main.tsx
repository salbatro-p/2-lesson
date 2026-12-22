import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import katex from 'katex';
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
 const [choice,setChoice]=useState<string|null>(null);
 const [score,setScore]=useState(0);
 useEffect(()=>{fetch(import.meta.env.BASE_URL+'data/bank_preview.json').then(r=>{if(!r.ok)throw Error('bank');return r.json()}).then(v=>setBank(BankSchema.parse(v).filter(i=>i.mode_tags.includes('taktik')))).catch(()=>setError(true));},[]);
 const ar=lang==='ar', q=bank[index];
 return <main className="arena" dir={ar?'rtl':'ltr'}>
 <header><strong>CALCFORGE</strong><div className="langs"><button aria-pressed={!ar} onClick={()=>setLang('tr')}>TR</button><button aria-pressed={ar} onClick={()=>setLang('ar')}>AR</button></div></header>
 <div className="eyebrow">{ar?'نسخة تجريبية':'GELİŞTİRME ÖNİZLEMESİ'}</div>
 <h1>{ar?'عاصفة التكتيك':'Taktik Fırtınası'}</h1>
 <div className="stats"><span>{ar?'السؤال':'Soru'} {index+1}/{bank.length}</span><span>{ar?'النقاط':'Puan'} <b data-testid="score">{score}</b></span></div>
 {error?<p role="alert">{ar?'تعذر تحميل الأسئلة':'Soru bankası yüklenemedi'}</p>:!q?<p>{ar?'جار التحميل':'Yükleniyor…'}</p>:<section className="question">
 <p>{ar?q.prompt_ar:q.prompt_tr}</p><Formula value={q.prompt_latex}/>
 <h2>{ar?'اختر الطريقة':'Yöntemi seç'}</h2>
 <div className="options">{q.method_options.map(o=><button key={o.id} disabled={choice!==null} onClick={()=>{setChoice(o.id);if(o.id===q.correct_method)setScore(s=>s+1)}} data-testid={'method-'+o.id}>{ar?o.ar:o.tr}</button>)}</div>
 {choice!==null&&<div role="status" className="feedback"><b>{choice===q.correct_method?(ar?'صحيح':'Doğru'):(ar?'غير صحيح':'Yanlış')}</b><p>{ar?q.hints[0]?.ar:q.hints[0]?.tr}</p><button onClick={()=>{setIndex(i=>(i+1)%bank.length);setChoice(null)}}>{ar?'التالي':'Sonraki'}</button></div>}
 </section>}
 </main>
}
const root=document.getElementById('root');if(!root)throw Error('Missing root');createRoot(root).render(<React.StrictMode><App/></React.StrictMode>);
