'use client';
import { sitePath } from '../../lib/site-path';

import Brand from '../../components/brand';
import {useState} from 'react';
import {qualities} from '../../data/qualities';
import {iconMeanings} from '../../data/icon-meanings';
import './qualities.css';
import '../imprimir/print.css';
export default function Qualities(){const [flipped,setFlipped]=useState<number[]>([]);return <div className="qualities-page"><header><Brand href={sitePath("/")}/><a href={sitePath("/cartas")}>52 cartas de interfaces ↗</a><a className="header-link" href={sitePath("/")}>Voltar ao portal</a></header><main><section className="qualities-intro"><p className="eyebrow">CARTAS DE QUALIDADES / MATERIAL ORIGINAL</p><h1>Seis qualidades.<br/><em>Outros olhares.</em></h1><p>Os nomes e as definições das suas cartas foram preservados integralmente. Nome, naipe e definição estão na frente. Selecione uma carta para ver o verso na cor desta qualidade, compartilhada com seus exemplos.</p><div className="qualities-actions"><a className="button outline" href="#significados-dos-icones">Conhecer os significados dos ícones</a><a className="button outline" href={sitePath("/identidade/ATIVar-naipes-SVG.zip")} download>Baixar os naipes em SVG</a><a className="button dark" href={sitePath("/imprimir")}>Imprimir as 58 cartas ↗</a><a className="button outline" href={sitePath("/referencias/cartas-qualidades-original.pdf")} target="_blank" rel="noreferrer">Abrir PDF original ↗</a><button className="button dark" onClick={()=>setFlipped(flipped.length===6?[]:qualities.map((_,i)=>i))}>{flipped.length===6?'Mostrar todas as frentes':'Mostrar todos os versos'}</button></div></section><section className="print-card-grid" aria-label="Seis cartas de qualidades">{qualities.map((q,i)=>{const back=flipped.includes(i);const code=`Q${String(i+1).padStart(2,'0')}`;return <button key={q.name} className="print-card" aria-pressed={back} aria-label={`${q.name}: ${back?'mostrar frente e definição':'mostrar verso'}`} onClick={()=>setFlipped(back?flipped.filter(n=>n!==i):[...flipped,i])}><img src={sitePath(`/impressao/cartas/${code}${back?'-verso':''}.png?v=pastel-astral-v5`)} alt={back?`Verso QUALIDADES na cor de ${q.name}.`:`${q.name}. ${q.text}`}/><span>{q.name} · {back?'Mostrar definição':'Mostrar verso'} ↻</span></button>})}</section><p className="qualities-source">Conteúdo: cartas fornecidas no PDF “RENACEE ATIV-EB Seq Didatica”, páginas 1–2. Apenas o design foi adaptado. As seis cartas de qualidades somam-se às 52 cartas de interfaces: 58 cartas no conjunto atual.</p><section className="icon-meanings" id="significados-dos-icones" aria-labelledby="icon-meanings-title">
<p className="eyebrow">IDENTIDADE ASTRAL / NAIPES AUTORAIS</p>
<h2 id="icon-meanings-title">O que cada ícone representa</h2>
<p className="icon-meanings-intro">Os ícones são interpretações poéticas das qualidades da IHC Feminista, desenvolvidas a partir da identidade astral do projeto. Estas explicações apresentam as escolhas visuais; as definições teóricas estão nas cartas acima.</p>
<div className="icon-meanings-grid">{iconMeanings.map(icon=><article key={icon.slug} aria-labelledby={`meaning-${icon.slug}`}>
<img src={sitePath(`/identidade/naipes/${icon.slug}.svg`)} alt="" aria-hidden="true" width="88" height="88" loading="lazy"/>
<div><h3 id={`meaning-${icon.slug}`}>{icon.name}</h3><p>{icon.description}</p></div>
</article>)}</div>
</section></main><footer><span>ATIVar · Cartas para uma IHC Plural</span><a href={sitePath("/cartas")}>Explorar interfaces →</a></footer></div>}
