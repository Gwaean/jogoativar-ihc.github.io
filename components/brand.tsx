import { sitePath } from '../lib/site-path';
import {brandName, brandSubtitle, brandTitle} from '../data/brand';
export default function Brand({href='/'}:{href?:string}) {
 return <a className="brand" href={sitePath(href)} aria-label={brandTitle}>
  <span className="brand-icon" aria-hidden="true">✳</span>
  <span className="brand-copy"><span className="brand-word">{brandName}</span><span className="brand-subtitle">{brandSubtitle}</span></span>
 </a>;
}
