import React from 'react';
import {createRoot} from 'react-dom/client';
import 'katex/dist/katex.min.css';
import './styles.css';
const root = document.getElementById('root');
if (!root) throw new Error('Missing root');
createRoot(root).render(<React.StrictMode><main className="min-h-screen bg-arena text-ink p-6"><h1>CalcForge</h1><p>Phase 0 — Architecture / البنية الهندسية</p></main></React.StrictMode>);