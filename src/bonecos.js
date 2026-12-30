/* ===== BONECOS: esculpidos, com esqueleto, pesos e animações, no Blender (pasta blender/ do repositório) ===== */
const MB=(()=>{const s=atob(MODELOS.dados),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);MODELOS.dados='';return b.buffer})();
const OSSOS={},ANIM={},EXPR=['piscar','aberta','ooo','sorriso','sorrisao','triste','bravo','surpresa','olhar_lado','olhar_cima'],LUG=MODELOS.lugares;
for(const k in MODELOS.ossos){const o=MODELOS.ossos[k];OSSOS[k]={n:o.length,nome:o.map(b=>b[0]),pai:o.map(b=>b[1]),p:o.map(b=>b.slice(2))};ANIM[k]={};
 for(const a in MODELOS.anim[k]){const[n,dur,loop,q,d]=MODELOS.anim[k][a];ANIM[k][a]={n,dur,loop,q:new Int16Array(MB,q,n*o.length*4),d:new Int16Array(MB,d,n*3)}}}
ANIM.humano.acenarL={...ANIM.humano.acenar,dur:2.7,loop:1}; // o mesmo aceno, repetido
const iH=n=>OSSOS.humano.nome.indexOf(n),PESCOCO=iH('pescoco'),CABECA=iH('cabeca'),CAB1=iH('cabelo1'),CAB2=iH('cabelo2');
const suaviza=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};

/* Luz dos bonecos: sombra quente na pele, brilho em faixa no cabelo, olhos molhados e um contorno de luz do céu. */
const luzBoneco=s=>{
 s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 extra;varying vec4 vEx;varying float vBoca;').replace('#include <begin_vertex>',`#include <begin_vertex>
 vEx=extra;vBoca=1.;
 #ifdef MORPHTARGETS_TEXTURE
 // boca fechada não deixa entrar luz: os dentes só clareiam quando ela abre
 if(abs(extra.z-${LUME.dentes})<.02)vBoca=smoothstep(.02,.35,morphTargetInfluences[${EXPR.indexOf('aberta')}]+morphTargetInfluences[${EXPR.indexOf('ooo')}]+morphTargetInfluences[${EXPR.indexOf('sorrisao')}])*.97+.03;
 #endif`);
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec4 vEx;varying float vBoca;').replace('#include <opaque_fragment>',`
 vec3 Lz=directionalLights[0].direction,Hz=normalize(Lz+geometryViewDir),Up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),alb=diffuseColor.rgb;
 float nl=dot(normal,Lz),nh=max(dot(normal,Hz),0.),fr=1.-max(dot(normal,geometryViewDir),0.);
 outgoingLight+=vEx.y*alb*directLight.color*vec3(.115,.036,.016)*smoothstep(-.40,.10,nl)*(1.-smoothstep(.05,.50,nl));
 vec3 Tz=normalize(Up-normal*dot(Up,normal)+1e-4);float th=dot(Tz,normalize(Hz+normal*.18));
 outgoingLight+=vEx.w*(pow(max(1.-th*th,0.),26.)*.16*smoothstep(-.1,.5,nl)*directLight.color+.02*hemisphereLights[0].skyColor)*(alb*1.6+.10);
 outgoingLight+=vEx.x*(pow(nh,mix(18.,110.,vEx.x))*.42*vEx.x*directLight.color*step(0.,nl)+vEx.x*hemisphereLights[0].skyColor*(.008+.30*pow(fr,3.))*(.5+.5*dot(normal,Up)));
 outgoingLight+=hemisphereLights[0].skyColor*(alb*.8+.10)*pow(fr,3.2)*(.30+.30*dot(normal,Up))*(1.-vEx.z);
 outgoingLight+=vEx.z*alb*(.25+.35*hemisphereLights[0].skyColor);
 outgoingLight=mix(outgoingLight,1.-exp(-outgoingLight*1.5),smoothstep(.35,1.1,max(outgoingLight.r,max(outgoingLight.g,outgoingLight.b)))*.62)*vBoca;
 #include <opaque_fragment>`)};
const matBoneco=()=>{const m=new THREE.MeshLambertMaterial({vertexColors:true,side:THREE.DoubleSide});m.onBeforeCompile=luzBoneco;return m};
const MAT_ROSTO=matBoneco(),MAT_CORPO=matBoneco(),MAT_ESTATUA=matBoneco(),SOMBRA_R=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking}),SOMBRA_C=SOMBRA_R.clone();
// brilho, pele, luz própria, fio de cabelo
const EXTRA={pele:[.16,1,0,0],cabelo:[0,0,0,1],iris:[1,0,.55,0],brilho:[0,0,1,0],tenis:[.3,0,0,0],sola:[.35,0,0,0],jaqueta:[.12,0,0,0],mochila:[.2,0,0,0]};
const POLIDO={olhos:1,oculos_armacao:.8,oculos_lente:1,coroa:1,coroa_joias:1,dentes:.6,lingua:.5,distintivo:.8,distintivo_jaqueta:.8,fone_conchas:.6,fone_arco:.5,dog_olhos:1,dog_nariz:.9,dog_lingua:.6,dog_medalha:1,pulseira:.5,capelo_pingente:.4},LUME={dentes:.45,olhos:.35,lingua:.2,dog_olhos:.2};

/* Crescimento: cada osso estica ou encolhe por conta própria e a malha acompanha com os mesmos pesos da pele.
   k = 1 na criança pequena, 0 no adulto; larg = porte; omb = ombros. */
function medidas(tipo,h,{k=0,larg=1,omb=1}={}){
 const O=OSSOS[tipo],n=O.n,gente=tipo=='humano',M=[],N=[],P=[],r=Math.sqrt(larg);
 const eixo={braco:'anteb',anteb:'mao',mao:'dedos',coxa:'canela',canela:'pe'};
 const HC=gente?1+.36*k:1.10+.42*k,t=gente?{quadril:[(1+.03*k)*larg,1-.11*k,(1+.07*k)*larg],coluna:[(1+.02*k)*larg,1-.11*k,(1+.13*k)*larg],peito:[(1-.07*k)*larg*omb,1-.09*k,(1+.04*k)*larg],pescoco:[(1-.02*k)*r,1-.30*k,(1-.02*k)*r]}:{quadril:[1,1,1-.18*k],coluna:[1,1,1-.18*k],peito:[1,1,1-.12*k],pescoco:[1+.12*k,1,1+.12*k]};
 t.ombro=t.peito;t.cabelo1=t.cabelo2=t.cabeca=t.orelha=[HC,HC,HC];
 const membro=gente?{braco:[1-.13*k,(1+.07*k)*r],anteb:[1-.13*k,(1+.07*k)*r],coxa:[1-.24*k,(1+.10*k)*r],canela:[1-.24*k,(1+.10*k)*r]}:{braco:[1-.34*k,1+.12*k],anteb:[1-.34*k,1+.12*k],coxa:[1-.34*k,1+.08*k],canela:[1-.34*k,1+.12*k]};
 const resto=gente?1+.06*k:1+.10*k;
 for(let i=0;i<n;i++){const[b,l]=O.nome[i].split('.'),m=membro[b];let A,B;
  if(m){const q=O.p[O.nome.indexOf(eixo[b]+'.'+l)],p=O.p[i],d=[q[0]-p[0],q[1]-p[1],q[2]-p[2]],L=hypot(...d),mk=(a,c)=>{const R=[];for(let y=0;y<3;y++)for(let x=0;x<3;x++)R.push((x==y?c:0)+(a-c)*d[y]*d[x]/L/L);return R};A=mk(m[0],m[1]);B=mk(1/m[0],1/m[1])}
  else{const e=t[b]||(b=='raiz'?[1,1,1]:b.startsWith('cauda')?[1,1,1]:[resto,resto,resto]);A=[e[0],0,0,0,e[1],0,0,0,e[2]];B=[1/e[0],0,0,0,1/e[1],0,0,0,1/e[2]]}
  M.push(A);N.push(B);const j=O.pai[i];if(j<0){P.push([0,0,0]);continue}
  const a=M[j],d=[0,1,2].map(x=>O.p[i][x]-O.p[j][x]);P.push([0,1,2].map(y=>P[j][y]+a[y*3]*d[0]+a[y*3+1]*d[1]+a[y*3+2]*d[2]))}
 // os pés voltam para o chão; depois tudo vai para a altura pedida
 const pe=O.nome.indexOf(gente?'pe.L':'mao.L'),cb=O.nome.indexOf('cabeca'),sobe=O.p[pe][1]*M[pe][4]-P[pe][1];for(let i=1;i<n;i++)P[i][1]+=sobe;
 const topo=gente?1.785:.90,e=h/(P[cb][1]+HC*(topo-O.p[cb][1])),A=new Float32Array(n*12),NN=new Float32Array(n*9);
 for(let i=0;i<n;i++){const p=P[i];p[0]*=e;p[1]*=e;p[2]*=e;for(let y=0;y<3;y++){let s=0;for(let x=0;x<3;x++){const v=M[i][y*3+x]*e;A[i*12+y*4+x]=v;s+=v*O.p[i][x];NN[i*9+y*3+x]=N[i][y*3+x]}A[i*12+y*4+3]=p[y]-s}}
 return{tipo,A,N:NN,P,e,cab:HC*e,perna:P[1][1]/O.p[1][1],olhos:P[cb][1]+HC*e*(gente?.105:.09)}}

/* O cabelo se acomoda por baixo do boné, do capelo e do arco do fone (medidas em cm no espaço da cabeça). */
const _h=[0,0,0];
function acomoda(q,x,y,z){x*=87.72;y=(y*100-161)/1.14;z=(z*100-1.7)/1.14;
 if(q=='fone'){const t=1-suaviza(1.3,4.4,abs(z+1.2)),e=hypot(x/12.5,(y-2.2)/15.2);if(t>0&&e>1){const f=lerp(1,1/e,t);x*=f;y=2.2+(y-2.2)*f}}
 else{const cy=q=='bone'?4.2:4.1,R=q=='bone'?[11.3,12.0,12.4]:[11.3,11.7,12.2],y0=(q=='bone'?6.2:6.5)+.1*(z+1.2),t=suaviza(y0-3.4,y0-.3,y),e=hypot(x/R[0],(y-cy)/R[1],(z+1.1)/R[2]);if(t>0&&e>.95){const f=lerp(1,.95/e,t);x*=f;y=cy+(y-cy)*f;z=-1.1+(z+1.1)*f}}
 _h[0]=x/87.72;_h[1]=(y*1.14+161)/100;_h[2]=(z*1.14+1.7)/100}

/* Junta as peças escolhidas em uma malha só, já com cores, rosto e idade. */
function fundir(nomes,md,cores,o={}){
 const ps=nomes.map(n=>[n,MODELOS.pecas[n]]).filter(p=>p[1]);let nv=0,nt=0;for(const[,p]of ps){nv+=p.v;nt+=p.t}
 const pos=new Float32Array(nv*3),nor=new Float32Array(nv*3),cor=new Float32Array(nv*3),ext=new Uint8Array(nv*4),ji=new Uint8Array(nv*4),jw=new Uint8Array(nv*4),ix=new(nv>65535?Uint32Array:Uint16Array)(nt*3),mf=o.morfos?EXPR.map(()=>new Float32Array(nv*3)):null;
 const pal=LUG.map(l=>{_c.set(cores[l]||'#fff');return[_c.r,_c.g,_c.b]}),A=md.A,N=md.N;let v0=0,i0=0;
 for(const[nome,p]of ps){const m=p.v,base=nome.replace('_leve',''),P=new Int16Array(MB,p.p,m*3),Q=new Int8Array(MB,p.n,m*3),C=new Uint8Array(MB,p.c,m*3),G=new Uint8Array(MB,p.l,m),J=p.j==null?null:new Uint8Array(MB,p.j,m*4),W=J&&new Uint8Array(MB,p.w,m*4),I=new Uint16Array(MB,p.i,p.t*3);
  const vs=[];for(const v in o.mix||{}){const K=p.k&&p.k['v_'+v];if(K&&o.mix[v])vs.push([o.mix[v],K[0]/127,new Int8Array(MB,K[1],m*3),K[2]==null?null:new Int8Array(MB,K[2],m*3)])}
  const ch=o.chapeu&&base.startsWith('cabelo')&&o.chapeu,pol=POLIDO[base],ex=LUG.map(l=>(EXTRA[l]||[pol||.05,0,LUME[base]||0,0]).map(x=>round(x*255)));
  for(let i=0;i<m;i++){const a=i*3,b=(v0+i)*3,c=(v0+i)*4;let x=P[a]*1e-4,y=P[a+1]*1e-4,z=P[a+2]*1e-4,u=Q[a],v=Q[a+1],w=Q[a+2];
   for(const[f,s,D,E]of vs){x+=f*s*D[a];y+=f*s*D[a+1];z+=f*s*D[a+2];if(E){u+=f*(E[a]-Q[a]);v+=f*(E[a+1]-Q[a+1]);w+=f*(E[a+2]-Q[a+2])}}
   if(ch){acomoda(ch,x,y,z);x=_h[0];y=_h[1];z=_h[2]}
   let X=0,Y=0,Z=0,U=0,V=0,T=0;for(let k=0;k<4;k++){const w8=J?W[i*4+k]/255:k?0:1;if(!w8)continue;const j=J?J[i*4+k]:p.o,r=j*12,g=j*9;ji[c+k]=j;jw[c+k]=J?W[i*4+k]:255;
    X+=w8*(A[r]*x+A[r+1]*y+A[r+2]*z+A[r+3]);Y+=w8*(A[r+4]*x+A[r+5]*y+A[r+6]*z+A[r+7]);Z+=w8*(A[r+8]*x+A[r+9]*y+A[r+10]*z+A[r+11]);
    U+=w8*(N[g]*u+N[g+1]*v+N[g+2]*w);V+=w8*(N[g+3]*u+N[g+4]*v+N[g+5]*w);T+=w8*(N[g+6]*u+N[g+7]*v+N[g+8]*w)}
   const L=hypot(U,V,T)||1,l=G[i],q=pal[l],k2=2/65025;pos[b]=X;pos[b+1]=Y;pos[b+2]=Z;nor[b]=U/L;nor[b+1]=V/L;nor[b+2]=T/L;
   cor[b]=q[0]*C[a]*C[a]*k2;cor[b+1]=q[1]*C[a+1]*C[a+1]*k2;cor[b+2]=q[2]*C[a+2]*C[a+2]*k2;ext.set(ex[l],c)}
  if(mf&&p.k)EXPR.forEach((e,k)=>{const K=p.k[e];if(!K)return;const D=new Int8Array(MB,K[1],m*3),s=K[0]/127*md.cab,F=mf[k];for(let i=0;i<m*3;i++)F[v0*3+i]=D[i]*s});
  for(let i=0;i<I.length;i++)ix[i0+i]=I[i]+v0;v0+=m;i0+=I.length}
 return{pos,nor,cor,ext,ji,jw,ix,mf}}
function geometria(f,pele=true){const g=new THREE.BufferGeometry(),B=THREE.BufferAttribute;g.setAttribute('position',new B(f.pos,3));g.setAttribute('normal',new B(f.nor,3));g.setAttribute('color',new B(f.cor,3));g.setAttribute('extra',new B(f.ext,4,true));
 if(pele){g.setAttribute('skinIndex',new B(f.ji,4));g.setAttribute('skinWeight',new B(f.jw,4,true))}g.setIndex(new B(f.ix,1));if(f.mf){g.morphAttributes.position=f.mf.map(a=>new B(a,3));g.morphTargetsRelative=true}return g}

/* Guarda-roupa: que peças e cores cada personagem usa em cada fase da vida. */
const MOCHILA={erick:'#ffc933',victor:'#e4583f',silva:'#7a4326',ezio:'#2f7f86'};
function figurino(ch){
 const c=ch.cfg,id=ch.id,ano=ch.ano??G0.ano,am=AMIGOS.includes(id),fim=G0.fim&&ch.ano==null,it=ch.ac||{},beca=G0.beca&&(am||c.ano==9),idade=c.ad?40:ANOS[ano].id+(fim?10:0),ex=c.ex||[];
 if(c.dog)return{tipo:'cachorro',rosto:[],corpo:DOG,longe:['dog_corpo_leve','dog_olhos','dog_nariz_leve','dog_lingua_leve','dog_coleira_leve'],cores:{},mix:{}};
 const jaq=!beca&&!fim&&am&&ano>=10,saia=c.saia&&!beca,curta=!c.ad&&ano<4,oc=c.oc||it.oculos||fim&&id=='victor',chapeu=beca?(G0.beca==1?'capelo':''):it.coroa?'coroa':c.bone||it.bone||(am&&id=='erick'&&ano>=6&&ano<10)?'bone':'',fone=it.fone||am&&!fim&&!beca&&ano>=10&&id=='silva';
 const rosto=['cabeca','olhos','sobrancelhas_'+(c.sob||'m'),'cilios_'+(c.sob=='f'?'f':'m'),'lingua','dentes'],corpo=['cabelo_'+c.est,'bracos','sola','cabedal','cadarcos'];
 if(c.barba||fim&&id=='silva')rosto.push('barba');if(c.bigode)rosto.push('bigode');if(c.est=='coque'&&!chapeu)corpo.push('cabelo_coque_liga');
 if(beca)corpo.push('beca','estola','gola','calca');
 else{corpo.push(...jaq||c.jaq?['jaqueta','peitilho','gola_jaqueta']:['camiseta','gola'],...saia?['saia','pernas']:curta?['bermuda','pernas']:['calca']);if(jaq)corpo.push('distintivo_jaqueta');if(c.avental)corpo.push('avental','avental_alcas')}
 if(chapeu=='bone')corpo.push('bone');if(chapeu=='capelo')corpo.push('capelo','capelo_pingente');if(chapeu=='coroa')corpo.push('coroa','coroa_joias');
 if(oc||c.escuro)corpo.push('oculos_armacao');if(it.oculos||c.escuro)corpo.push('oculos_lente');if(fone&&chapeu!='capelo')corpo.push('fone_arco','fone_conchas');
 if(it.cachecol||c.cachecol||fim&&id=='ezio')corpo.push('cachecol');if(c.laco&&!chapeu)corpo.push(c.est=='cacheado2'?'laco_alto':'laco');
 if(!c.ad&&!fim&&!beca&&!jaq&&ano<12||c.bolsa)corpo.push('mochila','mochila_alcas');
 if(!c.ad&&!jaq&&!beca&&ano>=8&&!fim)corpo.push('distintivo');if(am&&ano>=6)corpo.push('pulseira');
 const longe=[...rosto,...corpo].filter(n=>!['cilios_m','cilios_f','lingua','dentes','cadarcos','pulseira','distintivo','distintivo_jaqueta','coroa_joias'].includes(n)).map(n=>MODELOS.pecas[n+'_leve']?n+'_leve':n);
 const cores={pele:c.pele,cabelo:c.cab,iris:c.iris||'#5a3518',roupa:c.cor,acento:c.ac2||c.cor,gola:c.gola||'#fff7e2',calca:c.baixoCor||(saia?(c.ad?'#5a4a63':'#2c3a55'):ano<5||fim?'#2f5590':'#2c3f63'),meia:'#fff7e2',tenis:c.ad?c.sapato||'#5b3d2a':'#f3efe6',sola:c.ad?'#3a2a20':'#fdf8ec',jaqueta:beca?'#1c2b4a':c.ad?c.cor:'#26323a',mochila:c.bolsa||(ano==0?'#ffd23e':MOCHILA[id]||'#7a5aa8')};
 const cri=clamp((16.5-idade)/8.5,0,1),mix={...c.rosto||{}};if(!c.ad){for(const m in mix)mix[m]*=m=='robusto'?1-cri*.75:1;mix.crianca=max(cri,mix.crianca||0)}
 return{tipo:'humano',rosto,corpo,longe,cores,mix,chapeu:chapeu=='coroa'?'':chapeu||(fone?'fone':'')}}
const DOG=['dog_corpo','dog_olhos','dog_nariz','dog_lingua','dog_coleira','dog_medalha'];
function alturaDe(ch){const c=ch.cfg;if(c.dog)return .92*(ch.filhote?.5:1);if(c.ad)return 1.76*(c.alt||1);const ano=ch.ano??G0.ano,a=ANOS[ano].id+(G0.fim&&ch.ano==null?10:0),h=clamp(1.02+(a-5)*.063,1,1.78);return h*lerp(1,c.alt||1,clamp((a-9)/8,0,1))}

/* Veste e prepara; as malhas só são montadas quando o boneco aparece, em versão completa (perto) ou leve (longe). */
function despir(ch){for(const n in ch.malhas)for(const m of ch.malhas[n]){ch.g.remove(m);m.geometry.dispose()}ch.malhas={};ch.nv=''}
function vestir(ch){
 const f=ch.f=figurino(ch),h=ch.h=alturaDe(ch),c=ch.cfg,k=c.dog?(ch.filhote?1:0):c.ad?0:clamp((1.70-h/lerp(1,c.alt||1,.5))/.68,0,1),md=ch.md=medidas(f.tipo,h,{k,larg:lerp(c.larg||1,1,k*.6),omb:lerp(c.omb||1,1,k)}),O=OSSOS[f.tipo];
 despir(ch);ch.foto='';
 if(!ch.ossos){ch.ossos=O.nome.map(()=>new THREE.Bone());O.pai.forEach((p,i)=>p<0?ch.g.add(ch.ossos[i]):ch.ossos[p].add(ch.ossos[i]));ch.esq=new THREE.Skeleton(ch.ossos,O.nome.map(()=>new THREE.Matrix4()));ch.q=new Float32Array(O.n*4+3);ch.w={};ch.cara=EXPR.map(()=>0)}
 O.pai.forEach((p,i)=>{const a=md.P[i],b=p<0?[0,0,0]:md.P[p];ch.ossos[i].position.set(a[0]-b[0],a[1]-b[1],a[2]-b[2]);ch.esq.boneInverses[i].makeTranslation(-a[0],-a[1],-a[2])});
}
function montarMalhas(ch,nv){const f=ch.f,o={mix:f.mix,chapeu:f.chapeu},faz=(nomes,mat,som,op)=>{const m=new THREE.SkinnedMesh(geometria(fundir(nomes,ch.md,f.cores,op)),mat);m.bind(ch.esq,new THREE.Matrix4());m.boundingSphere=new THREE.Sphere(new THREE.Vector3(0,ch.h*.55,0),ch.h*.95);m.castShadow=m.receiveShadow=true;m.customDepthMaterial=som;m.visible=false;ch.g.add(m);return m};
 ch.malhas[nv]=nv=='perto'?[...f.rosto.length?[faz(f.rosto,MAT_ROSTO,SOMBRA_R,{...o,morfos:1})]:[],faz(f.corpo,MAT_CORPO,SOMBRA_C,o)]:[faz(f.longe,MAT_CORPO,SOMBRA_C,o)]}
let obra=0;                                    // no máximo uma montagem pesada por quadro
let alcance=TOUCH?8:14;                        // até onde o boneco aparece com todos os detalhes
function nivel(ch,d){const lim=alcance+(ch.nv=='perto'?1.5:0),q=ch.sempre||d<lim?'perto':'longe';if(ch.nv==q)return;
 if(!ch.malhas[q]){if(obra&&ch.nv&&!ch.sempre)return;obra++;montarMalhas(ch,q)}
 for(const n in ch.malhas)for(const m of ch.malhas[n])m.visible=n==q;ch.nv=q}

/* Mistura uma animação na pose atual. O peso pode variar por osso (máscara). */
const MASC={};{const m=(f)=>Float32Array.from(OSSOS.humano.nome,n=>f(n.split('.')[0]));
 MASC.cima=m(n=>({coluna:.35,peito:.7,pescoco:.6,cabeca:.5}[n]??(['ombro','braco','anteb','mao','dedos','polegar'].includes(n)?1:0)));MASC.esq=Float32Array.from(OSSOS.humano.nome,n=>/^(ombro|braco|anteb|mao|dedos|polegar)\.L/.test(n)?1:/^(coluna|peito)$/.test(n)?.5:0);MASC.dir=Float32Array.from(OSSOS.humano.nome,n=>/^(ombro|braco|anteb|mao|dedos|polegar)\.R/.test(n)?1:/^(coluna|peito)$/.test(n)?.5:0);MASC.sodir=Float32Array.from(OSSOS.humano.nome,n=>/^(ombro|braco|anteb|mao|dedos|polegar)\.R/.test(n)?1:0);MASC.bracos=m(n=>['ombro','braco','anteb','mao','dedos','polegar'].includes(n)?1:0);MASC.pernas=m(n=>['quadril','coxa','canela','pe','ponta'].includes(n)?1:['coluna','peito'].includes(n)?.5:0)}
function soma(q,A,p,w,mk){if(w<.004)return;const n=A.n,nb=(q.length-3)/4,Q=A.q,D=A.d;let i,j,t;if(A.loop){const f=((p%1)+1)%1*n;i=floor(f)%n;j=(i+1)%n;t=f-floor(f)}else{const f=clamp(p,0,1)*(n-1);i=min(floor(f),n-2);j=i+1;t=f-i}
 const a=i*nb*4,b=j*nb*4,s=1/32767;for(let k=0;k<nb;k++){const g=mk?w*mk[k]:w;if(g<=0)continue;const o=k*4;let x0=(Q[a+o]*(1-t)+Q[b+o]*t)*s,x1=(Q[a+o+1]*(1-t)+Q[b+o+1]*t)*s,x2=(Q[a+o+2]*(1-t)+Q[b+o+2]*t)*s,x3=(Q[a+o+3]*(1-t)+Q[b+o+3]*t)*s;
  if(g>=.999){q[o]=x0;q[o+1]=x1;q[o+2]=x2;q[o+3]=x3;continue}const h=q[o]*x0+q[o+1]*x1+q[o+2]*x2+q[o+3]*x3<0?-g:g,e=1-g;q[o]=q[o]*e+x0*h;q[o+1]=q[o+1]*e+x1*h;q[o+2]=q[o+2]*e+x2*h;q[o+3]=q[o+3]*e+x3*h}
 const g=mk?w*mk[1]:w,o=nb*4;for(let k=0;k<3;k++)q[o+k]=q[o+k]*(1-g)+(D[i*3+k]*(1-t)+D[j*3+k]*t)*1e-4*g}
// gira um osso nos eixos do pai: y (lado), x (cima e baixo), z (inclina)
function gira(q,i,ay,ax,az=0){const o=i*4,mul=(w,x,y,z)=>{const a=q[o],b=q[o+1],c=q[o+2],d=q[o+3];q[o]=w*a-x*b-y*c-z*d;q[o+1]=w*b+x*a+y*d-z*c;q[o+2]=w*c-x*d+y*a+z*b;q[o+3]=w*d+x*c-y*b+z*a};
 if(az)mul(cos(az/2),0,0,sin(az/2));if(ax)mul(cos(ax/2),sin(ax/2),0,0);if(ay)mul(cos(ay/2),0,sin(ay/2),0)}
function aplica(ch){const q=ch.q,n=ch.ossos.length,p=ch.md.P[1],e=ch.md.perna,o=n*4;for(let i=0;i<n;i++){const k=i*4,l=1/(hypot(q[k],q[k+1],q[k+2],q[k+3])||1);ch.ossos[i].quaternion.set(q[k+1]*l,q[k+2]*l,q[k+3]*l,q[k]*l)}ch.ossos[1].position.set(p[0]+q[o]*e,p[1]+q[o+1]*e,p[2]+q[o+2]*e)}

/* Humor do rosto */
const HUMOR={bem:{sorriso:.45},feliz:{sorrisao:.95},curioso:{surpresa:.45,sorriso:.25},surpreso:{surpresa:.9,ooo:.35},triste:{triste:.9},bravo:{bravo:.8}};
const humorDe=t=>/medo|saudade|sozinh|desculp|chor|triste|brig|perdi|sumiu|difícil|\.\.\./i.test(t)?'triste':/uau|nossa|sério\?|o quê|não acredito/i.test(t)?'surpreso':/!/.test(t)?'feliz':/\?/.test(t)?'curioso':'bem';
let quemFala=null,ouvinte=null;
const cabecaDe=c=>_v.set(c.x,c.y+c.md.olhos,c.z);
function olharPara(c){if(c.mira)return c.mira;if(modo=='dlg'&&quemFala){const o=c==quemFala?ouvinte:quemFala;return o&&o!=c&&hypot(o.x-c.x,o.z-c.z)<9?cabecaDe(o):null}
 if(c.id==G0.ctl)return acao?.c&&c.vel<1?cabecaDe(acao.c):null;const e=eu();return e.md&&hypot(e.x-c.x,e.z-c.z)<7?cabecaDe(e):c.par2?cabecaDe(c.par2):null}
function gesto(c,n,vel=1,mk=null){if(c.gs&&c.gs.t<c.gs.d*.7||c.cfg.dog)return;const A=ANIM.humano[n];c.gs={A,t:0,d:A.dur/vel,mk}}

function poseGente(c,dt,d){
 const A=ANIM.humano,q=c.q,w=c.w,v=c.vel,e=c.md.perna,vai=(k,a,r)=>w[k]=(w[k]||0)+(a-(w[k]||0))*min(1,dt*r);
 soma(q,A.parado,perf/A.parado.dur+c.fase,1);
 // cada um tem seu jeito de ficar parado: mãos na cintura, mãos atrás das costas ou soltas
 c.jt=(c.jt??random()*6)-dt;if(c.jt<0){c.jt=6+random()*9;c.jeito=random()<.5?0:pick(c.cfg.jeito||['cintura','maos_atras'])}const jw=vai('jeito',c.jeito&&v<.2&&!(c.fala>0)&&!c.gs&&!c.festa&&!(c.id==G0.ctl&&bagagem)?1:0,4);if(c.jeito)c.jl=c.jeito;if(c.jl&&jw>.01)soma(q,A[c.jl],perf/A[c.jl].dur+c.fase,jw);
 // passada do tamanho das pernas; andar vira corrida conforme a velocidade
 const r=clamp((v/Math.sqrt(e)-1.5)/4.6,0,1),mov=vai('mov',v>.25?1:0,9),cor=vai('cor',r,8);c.fm=(c.fm||0)+dt*min(v/(lerp(1.10,2.05,r)*e),lerp(2,2.75,r)/Math.sqrt(e)*.92);
 if(cor<.98)soma(q,A.andar,c.fm,mov);soma(q,A.correr,c.fm,mov*cor);
 const ar=vai('ar',c.chao||cena?0:1,16);soma(q,A.pulo,.5-c.vy/15,ar);if(c.chao&&c.noAr){c.imp=.26;c.noAr=0}if(!c.chao&&!cena)c.noAr=1;if(c.imp>0){c.imp-=dt;soma(q,A.pegar,.30,sin(clamp(c.imp/.26,0,1)*PI)*.42,MASC.pernas)}
 const fl=vai('fala',c.fala>0?1:0,7);if(fl>.01){c.tf=(c.tf||0)+dt/A.falar.dur;soma(q,A.falar,c.tf,fl,v>.4?MASC.cima:null)}
 const cg=vai('carga',c.id==G0.ctl&&bagagem?1:0,9);soma(q,A.carregar,perf/2,cg,MASC.cima);
 if(c.alegre>0)c.alegre-=dt;const lc=c.festa?(typeof c.festa=='string'?c.festa:'comemorar'):c.alegre>0&&v<.5?'comemorar':'';if(lc)c.lc=lc;const lw=vai('laco',lc?1:0,8);if(c.lc&&lw>.01){const L=A[c.lc]||A.acenar;c.tl=(c.tl??c.fase)+dt/L.dur*(c.ritmo||1);soma(q,L,c.tl,lw,c.mkl||null)}if(c.braco)soma(q,A.acenarL,perf/A.acenarL.dur,1,MASC.sodir);
 if(c.gs){const s=c.gs;s.t+=dt;if(s.t>=s.d)c.gs=null;else soma(q,s.A,s.t/s.d,min(1,s.t/.13,(s.d-s.t)/.18),s.mk||(v>1?MASC.cima:null))}
 // cabeça e olhar
 const a=d<40?olharPara(c):null;let yw=0,pt=0;if(a){let g=(atan2(a.x-c.x,a.z-c.z)-c.ang)%(2*PI);if(g>PI)g-=2*PI;if(g<-PI)g+=2*PI;if(abs(g)<2.1){yw=clamp(g,-1.05,1.05);pt=clamp(-atan2(a.y-c.y-c.md.olhos,hypot(a.x-c.x,a.z-c.z)),-.5,.5)}}
 c.sal=(c.sal||0)-dt;if(c.sal<0){const solto=!a&&random()<.4;c.sal=solto?.5+random()*.8:.5+random()*1.6;c.sx=(random()-.5)*(solto?.7:.10);c.sy=(random()-.5)*(solto?.26:.06)}
 if(!a){yw=c.sx*.5;pt=-c.sy*.5}
 c.oy=(c.oy||0)+(yw-(c.oy||0))*min(1,dt*6);c.op=(c.op||0)+(pt-(c.op||0))*min(1,dt*6);gira(q,PESCOCO,c.oy*.42,c.op*.4);gira(q,CABECA,c.oy*.52,c.op*.6);
 c.gx=clamp((yw-c.oy*.94+c.sx)/.314,-1.15,1.15);c.gy=clamp((c.op-pt+c.sy)/.314,-.9,.8);
 // cabelo comprido balança atrasado em relação ao corpo
 if(d<16&&(c.cfg.est=='comprido'||c.cfg.est=='cacheado2')){const H=c.hb||(c.hb=[0,0,0,0]),al=clamp(v*.055,0,.5)+(v>.5?sin(c.fm*4*PI)*.10:sin(perf*1.3+c.fase)*.02)-(c.chao?0:c.vy*.05),la=clamp((c.ang-(c.an0??c.ang))/max(dt,.001)*-.05,-.4,.4);H[1]+=((al-H[0])*95-H[1]*9)*min(dt,.04);H[0]+=H[1]*min(dt,.04);H[3]+=((la-H[2])*95-H[3]*9)*min(dt,.04);H[2]+=H[3]*min(dt,.04);gira(q,CAB1,0,H[0]*.6,H[2]*.5);gira(q,CAB2,0,H[0]*.7,H[2]*.7)}c.an0=c.ang;
 if(c.nv=='perto')expressao(c,dt)}
function expressao(c,dt){const m=c.malhas.perto[0].morphTargetInfluences,f=c.cara,fala=c.fala>0;if(c.hm>0&&(c.hm-=dt)<=0)c.humor='bem';const h=HUMOR[c.festa||c.alegre>0?'feliz':c.humor||'bem'];
 c.pis=(c.pis??random()*4)-dt;if(c.pis<0)c.pis=1.8+random()*3.6;if(fala){c.sil=(c.sil||0)-dt;if(c.sil<0){c.sil=.06+random()*.10;const z=random();c.b1=z<.2?.05:.3+random()*.7;c.b2=random()<.35?.3+random()*.6:0}}else c.b1=c.b2=0;
 EXPR.forEach((k,i)=>{if(i>7){m[i]=f[i]+=((i==8?c.gx:c.gy)-f[i])*min(1,dt*26);return}let a=(h[k]||0)*(fala&&k!='triste'?.6:1),r=9;if(k=='piscar'){f[i]=c.pis<.17?sin(c.pis/.17*PI)*(1-.25*f[4]):0;m[i]=f[i];return}if(k=='aberta'){a=max(a,c.b1||0);r=22}if(k=='ooo'){a=max(a,c.b2||0);r=20}f[i]+=(a-f[i])*min(1,dt*r);m[i]=f[i]})}

const oC=n=>OSSOS.cachorro.nome.indexOf(n),CAO_P=oC('pescoco'),CAO_C=oC('cabeca');
function poseCao(c,dt,d){const A=ANIM.cachorro,q=c.q,w=c.w,v=c.vel,vai=(k,a,r)=>w[k]=(w[k]||0)+(a-(w[k]||0))*min(1,dt*r),e=eu(),pe=e.md&&modo!='titulo'?hypot(e.x-c.x,e.z-c.z):99;
 c.quieto=v>.3?0:(c.quieto||0)+dt;if(pe>9)c.oi=1;if(pe<4&&c.oi){c.oi=0;c.alegre=2.4}if(c.alegre>0)c.alegre-=dt;
 soma(q,A.parado,perf/3+c.fase,1);soma(q,A.sentar,perf/3+c.fase,vai('sen',c.senta||c.quieto>3.2&&!(c.alegre>0)&&!c.festa?1:0,5));
 const r=clamp((v-2.6)/2.4,0,1),mov=vai('mov',v>.25?1:0,10),cor=vai('cor',r,8);c.fm=(c.fm||0)+dt*min(v/lerp(.62,1.35,r)/c.md.e,lerp(2.9,3.3,r));soma(q,A.andar,c.fm,mov);soma(q,A.correr,c.fm,mov*cor);
 const fe=vai('fel',(c.festa||c.alegre>0)&&v<.4?1:0,8);c.tl=(c.tl||0)+dt/A.feliz.dur;soma(q,A.feliz,c.tl,fe);
 const a=c.mira||(pe<8?cabecaDe(e):null);let yw=0,pt=0;if(a){let g=(atan2(a.x-c.x,a.z-c.z)-c.ang)%(2*PI);if(g>PI)g-=2*PI;if(g<-PI)g+=2*PI;if(abs(g)<2){yw=clamp(g,-1,1);pt=clamp(-atan2(a.y-c.y-c.h*.8,hypot(a.x-c.x,a.z-c.z)),-.6,.3)}}
 c.oy=(c.oy||0)+(yw-(c.oy||0))*min(1,dt*6);c.op=(c.op||0)+(pt-(c.op||0))*min(1,dt*6);gira(q,CAO_P,c.oy*.45,c.op*.4);gira(q,CAO_C,c.oy*.5,c.op*.5)}

function animar(c,dt){if(!c.on)return;const g=c.g;g.position.set(c.x,c.y,c.z);g.rotation.y=c.ang;c.fala=max(0,(c.fala||0)-dt);
 const d=hypot(cam.position.x-c.x,cam.position.y-c.y-1,cam.position.z-c.z);g.visible=d<170;if(!g.visible)return;nivel(c,d);
 c.adt=(c.adt||0)+dt;c.nq=(c.nq||0)+1;if(d>26&&c.nq%(d>70?4:2))return;dt=min(c.adt,.2);c.adt=0;(c.cfg.dog?poseCao:poseGente)(c,dt,d);aplica(c)}

/* Boneco parado em uma pose, para os colegas escondidos e os filhotes que fazem parte das missões. */
function estatua(cfg,pose,p,extra={}){const ch={cfg,id:'',ac:{},g:new THREE.Group(),fase:0,...extra};vestir(ch);const f=fundir(ch.f.longe,ch.md,ch.f.cores,{mix:ch.f.mix}),A=ANIM[ch.f.tipo][pose];soma(ch.q,A,p,1);aplica(ch);ch.g.updateMatrixWorld(true);
 const M=ch.ossos.map((b,i)=>new THREE.Matrix4().multiplyMatrices(b.matrixWorld,ch.esq.boneInverses[i]).elements),n=f.pos.length/3;
 for(let i=0;i<n;i++){const a=i*3,x=f.pos[a],y=f.pos[a+1],z=f.pos[a+2],u=f.nor[a],v=f.nor[a+1],w=f.nor[a+2];let X=0,Y=0,Z=0,U=0,V=0,W=0;for(let k=0;k<4;k++){const s=f.jw[i*4+k]/255;if(!s)continue;const m=M[f.ji[i*4+k]];X+=s*(m[0]*x+m[4]*y+m[8]*z+m[12]);Y+=s*(m[1]*x+m[5]*y+m[9]*z+m[13]);Z+=s*(m[2]*x+m[6]*y+m[10]*z+m[14]);U+=s*(m[0]*u+m[4]*v+m[8]*w);V+=s*(m[1]*u+m[5]*v+m[9]*w);W+=s*(m[2]*u+m[6]*v+m[10]*w)}f.pos.set([X,Y,Z],a);f.nor.set([U,V,W],a)}
 const m=new THREE.Mesh(geometria(f,false),MAT_ESTATUA);m.castShadow=m.receiveShadow=true;return m}

/* Retratos em 3D para os botões e os diálogos: um clique de cada rosto, tirado com a mesma cena. */
const camFoto=new THREE.PerspectiveCamera(22,1,.1,9),fundoFoto=new THREE.Mesh(new THREE.PlaneGeometry(8,8),new THREE.MeshBasicMaterial({fog:false})),telaFoto=document.createElement('canvas'),filaFotos=[];telaFoto.width=telaFoto.height=176;fundoFoto.visible=false;scene.add(fundoFoto);
function pedeFoto(c,fn){if(c.foto)return fn(c.foto);const f=filaFotos.find(x=>x.c==c);if(f)f.fn.push(fn);else filaFotos.push({c,fn:[fn]})}
function tirarFoto(c){if(!c.malhas.perto)montarMalhas(c,'perto');const g=c.g,Y=300,cao=c.cfg.dog,A=ANIM[c.f.tipo].parado,vis=g.visible,ms=[];for(const n in c.malhas)for(const m of c.malhas[n]){ms.push([m,m.visible]);m.visible=n=='perto'}
 const pose=c.ossos.map(b=>b.quaternion.clone()),quadril=c.ossos[1].position.clone();soma(c.q,A,.06,1);aplica(c);g.visible=true;g.position.set(0,Y,0);g.rotation.y=0;const cara=c.malhas.perto[0].morphTargetInfluences,gu=cara&&[...cara];if(cara){cara.fill(0);cara[EXPR.indexOf('sorriso')]=.8}
 const r=c.md.cab*(cao?.17:.172),y=Y+c.md.olhos+r*.10,z=cao?.30*c.md.e:0,a=cao?.62:.30,D=r*(cao?9.4:8.3);camFoto.position.set(sin(a)*D,y+D*.05,z+cos(a)*D);camFoto.lookAt(0,y,z);fundoFoto.visible=true;fundoFoto.position.set(-sin(a)*2.2,y,z-cos(a)*2.2);fundoFoto.rotation.y=a;fundoFoto.material.color.set(c.cfg.cor).lerp(_c.set('#ffe9b0'),.58);
 sol.color.set('#fff3dd');sol.intensity=2.5;hemi.color.set('#fff');hemi.intensity=1.7;sol.target.position.set(0,Y,0);sol.position.set(55,Y+70,85);
 const vp=new THREE.Vector4(),s=176/pr,cv=renderer.domElement;renderer.getViewport(vp);renderer.shadowMap.autoUpdate=false;renderer.setScissorTest(true);renderer.setViewport(0,0,s,s);renderer.setScissor(0,0,s,s);g.updateMatrixWorld(true);c.esq.update();renderer.render(scene,camFoto);telaFoto.getContext('2d').drawImage(cv,0,cv.height-176,176,176,0,0,176,176);
 renderer.setScissorTest(false);renderer.setViewport(vp);renderer.shadowMap.autoUpdate=true;fundoFoto.visible=false;c.ossos.forEach((b,i)=>b.quaternion.copy(pose[i]));c.ossos[1].position.copy(quadril);if(cara)gu.forEach((x,i)=>cara[i]=x);for(const[m,v]of ms)m.visible=v;g.position.set(c.x,c.y,c.z);g.rotation.y=c.ang;g.visible=vis;return c.foto=telaFoto.toDataURL('image/jpeg',.9)}
function revelarFotos(){let n=0;while(filaFotos.length&&n++<2){const{c,fn}=filaFotos.shift(),u=tirarFoto(c);fn.forEach(f=>f(u))}if(n)tempoDia(0)}
