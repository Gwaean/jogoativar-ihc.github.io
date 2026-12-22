import { sitePath } from '../lib/site-path';
import type {Metadata} from 'next';
import {brandTitle} from '../data/brand';
import './globals.css';
import './orbita.css';
import './glass.css';
export const metadata:Metadata={title:brandTitle,description:'ATIVar — Cartas para uma IHC Plural. Um jogo educacional para investigar interfaces, discutir a IHC feminista e construir propostas em grupo.',icons:{icon:sitePath('/favicon.svg')}};
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="pt-BR"><body>{children}</body></html>}
