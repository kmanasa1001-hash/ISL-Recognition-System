import React,{useEffect,useRef,useState} from 'react';
import {Camera,Upload,Volume2,Hand,BookOpen,Activity,RefreshCw} from 'lucide-react';
const API=import.meta.env.VITE_API_URL||'http://127.0.0.1:8000';
const LABELS=['HELLO','THANK_YOU','HELP','YES','NO'];
export default function App(){
 const videoRef=useRef(null), streamRef=useRef(null), recorderRef=useRef(null), liveTimerRef=useRef(null), busyRef=useRef(false);
 const [tab,setTab]=useState('live'),[status,setStatus]=useState('Camera is off'),[result,setResult]=useState('—'),[confidence,setConfidence]=useState(0),[modelReady,setModelReady]=useState(false),[signs,setSigns]=useState([]),[phrase,setPhrase]=useState('HELLO'),[uploading,setUploading]=useState(false);
 useEffect(()=>{fetch(API+'/health').then(r=>r.json()).then(d=>setModelReady(d.model_ready)).catch(()=>setStatus('Backend not connected'));fetch(API+'/api/v1/signs').then(r=>r.json()).then(setSigns).catch(()=>{});return()=>stopCamera()},[]);
 async function startCamera(){try{
 const s=await navigator.mediaDevices.getUserMedia({video:{facingMode:'user'},audio:false});
 streamRef.current=s;videoRef.current.srcObject=s;await videoRef.current.play();
 if(!window.MediaRecorder) throw new Error('MediaRecorder is not supported in this browser');
 const mime=MediaRecorder.isTypeSupported('video/webm;codecs=vp8')?'video/webm;codecs=vp8':'video/webm';
 const recorder=new MediaRecorder(s,{mimeType:mime});recorderRef.current=recorder;
 recorder.ondataavailable=async ev=>{
  if(!ev.data||ev.data.size<1000||busyRef.current)return;
  busyRef.current=true;
  try{const fd=new FormData();fd.append('file',new File([ev.data],'live-sign.webm',{type:'video/webm'}));
   const r=await fetch(API+'/api/v1/predict-video',{method:'POST',body:fd});const d=await r.json();
   if(r.ok&&d.model_ready){setResult(d.label||'Uncertain');setConfidence(d.confidence||0)}
   else if(!d.model_ready)setStatus('Camera active · train the AI model first');
   else setStatus(d.detail||'Live prediction failed');
  }catch(err){setStatus('Live inference error: '+err.message)}finally{busyRef.current=false}
 };
 recorder.start(2500);setStatus('Camera active · analyzing short video segments');
 }catch(e){setStatus('Camera permission or recording error: '+e.message)}}
 function stopCamera(){if(recorderRef.current&&recorderRef.current.state!=='inactive')recorderRef.current.stop();recorderRef.current=null;streamRef.current?.getTracks().forEach(t=>t.stop());streamRef.current=null;setStatus('Camera is off')}
 async function uploadVideo(e){const f=e.target.files?.[0];if(!f)return;const fd=new FormData();fd.append('file',f);setUploading(true);try{const r=await fetch(API+'/api/v1/predict-video',{method:'POST',body:fd});const d=await r.json();if(!r.ok)throw new Error(d.detail||'Prediction failed');setResult(d.label||'Model not trained');setConfidence(d.confidence||0);setModelReady(d.model_ready)}catch(err){setStatus(err.message)}finally{setUploading(false)}}
 function speak(){if(!('speechSynthesis'in window)){setStatus('Speech synthesis is unavailable');return}speechSynthesis.speak(new SpeechSynthesisUtterance(result.replaceAll('_',' ')))}
 return <div className="app"><header><div className="brand"><div className="logo"><Hand/></div><div><b>ISL Connect</b><small>AI Sign Language Translator</small></div></div><span className="pill">● {modelReady?'AI model ready':'Training model required'}</span></header>
 <main><section className="hero"><div><span className="eyebrow">INDIAN SIGN LANGUAGE · ACCESSIBILITY</span><h1>Every gesture<br/><em>has a voice.</em></h1><p>Translate supported Indian Sign Language signs into text and speech, or learn signs through a visual phrase library.</p></div><div className="heroIcon"><Hand size={90}/><span>ISL</span></div></section>
 <nav>{[['live','Live translate'],['upload','Upload video'],['learn','Text to sign']].map(([id,t])=><button className={tab===id?'active':''} onClick={()=>setTab(id)} key={id}>{t}</button>)}</nav>
 {tab==='live'&&<section className="panel"><div className="panelHead"><div><h2>Live sign recognition</h2><p>Allow camera access to preview your signing.</p></div><Activity/></div><div className="camera"><video ref={videoRef} playsInline muted/><div className="cameraOverlay">{status}</div></div><div className="actions"><button onClick={startCamera}><Camera size={17}/> Start camera</button><button className="secondary" onClick={stopCamera}><RefreshCw size={17}/> Stop</button></div><p className="hint">Live mode sends short recorded camera segments to the backend for inference. Train the model first; webcam access requires localhost or HTTPS.</p></section>}
 {tab==='upload'&&<section className="panel"><div className="panelHead"><div><h2>Translate a recorded sign</h2><p>Upload an MP4, MOV, AVI or WEBM clip.</p></div><Upload/></div><label className="drop"><Upload size={28}/><b>{uploading?'Analyzing video…':'Choose a video'}</b><span>Short, well-lit clips with one sign per video work best.</span><input type="file" accept="video/*" onChange={uploadVideo}/></label></section>}
 {tab==='learn'&&<section className="panel"><div className="panelHead"><div><h2>Text to sign library</h2><p>Choose a supported phrase to see its reference entry.</p></div><BookOpen/></div><select value={phrase} onChange={e=>setPhrase(e.target.value)}>{(signs.length?signs:LABELS.map(gloss=>({gloss,english:gloss.replace('_',' ')}))).map(s=><option key={s.gloss} value={s.gloss}>{s.english||s.gloss}</option>)}</select><div className="signCard"><Hand size={46}/><h3>{phrase.replaceAll('_',' ')}</h3><p>Reference sign media must be supplied and validated by an ISL educator. This starter does not invent gesture instructions.</p></div></section>}
 <section className="result"><div><span className="eyebrow">TRANSLATION OUTPUT</span><h2>{result.replaceAll('_',' ')}</h2><p>{confidence?`Model confidence: ${(confidence*100).toFixed(1)}%`:'No prediction yet'}</p></div><button onClick={speak} className="speak"><Volume2/> Speak</button></section>
 <footer>Built for accessible communication · Validate signs with Deaf ISL users and qualified educators.</footer></main></div>
}
