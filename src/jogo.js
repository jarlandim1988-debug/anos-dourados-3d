/* ===== CONFIGURAÇÃO DOS PERSONAGENS (mude aparência e nomes aqui) ===== */
const AMIGOS=['erick','victor','silva','ezio'];
const CFG={
 // cor da roupa, pele, cab(elo), est(ilo), sob(rancelha), iris, rosto = mistura de tipos, larg(ura), omb(ros), alt(ura), ano em que entra
 erick:{nome:'Erick',cor:'#d8402f',pele:'#e8b48c',cab:'#4a2c1a',est:'topete',sob:'m',iris:'#7a4a22',ano:0,par:'bia',casa:'erick',trab:'lanchonete'},
 victor:{nome:'Victor',cor:'#2a67c9',pele:'#bb8057',cab:'#14110f',est:'cacheado',sob:'g',iris:'#5a3516',rosto:{robusto:.25},alt:1.02,ano:0,par:'lara',casa:'victor',trab:'oficina'},
 silva:{nome:'Silva',cor:'#23894a',pele:'#714732',cab:'#14110f',est:'curto',sob:'g',iris:'#4a2a14',rosto:{robusto:.75},larg:1.07,alt:.985,ano:4,par:'julia',casa:'silva',trab:'mercado'},
 ezio:{nome:'Ezio',cor:'#a3480c',pele:'#f0c9a4',cab:'#8a5a2b',est:'franja',sob:'m',iris:'#4f8a4a',rosto:{feminino:.35},larg:.94,alt:1.035,ano:6,par:'nina',casa:'ezio',trab:'livraria'},
 bia:{nome:'Bia',cor:'#b0317f',pele:'#9c6544',cab:'#2a1710',est:'cacheado2',sob:'f',iris:'#5a3318',rosto:{feminino:1},larg:.92,omb:.92,alt:.94,ano:9,saia:1},
 lara:{nome:'Lara',cor:'#00808a',pele:'#f0c9a4',cab:'#b5652c',est:'comprido',sob:'f',iris:'#3f8f86',rosto:{feminino:.9,crianca:.15},larg:.91,omb:.92,alt:.95,ano:9},
 julia:{nome:'Júlia',cor:'#a36a00',pele:'#6f4630',cab:'#15100d',est:'coque',sob:'f',iris:'#3f2412',rosto:{feminino:1.1},larg:.93,omb:.92,alt:.93,ano:9,saia:1},
 nina:{nome:'Nina',cor:'#6b4bb8',pele:'#dba77d',cab:'#231a18',est:'comprido',sob:'f',iris:'#7a5a2a',rosto:{feminino:.8,crianca:.3},larg:.9,omb:.91,alt:.92,laco:1,ano:9},
 helena:{nome:'Professora Helena',cor:'#8c3b7a',pele:'#d9a27a',cab:'#5b3420',est:'coque',sob:'f',rosto:{feminino:.9},larg:.95,omb:.94,alt:.95,saia:1,baixoCor:'#3d3350',at:[-38,-53],ad:1,oc:1},
 davi:{nome:'Professor Davi',cor:'#b3361f',pele:'#7b4d33',cab:'#17100d',est:'curto',sob:'g',rosto:{robusto:.5},larg:1.06,alt:1.03,baixoCor:'#2a2f3d',sapato:'#f3efe6',at:[-74,-73],ad:1,bone:1},
 raimundo:{nome:'Seu Raimundo',cor:'#4d6b75',pele:'#b57b54',cab:'#cfcfcf',est:'curto',sob:'g',rosto:{idoso:.8},bigode:1,baixoCor:'#4a3f36',at:[-53,-19],ad:1},
 cida:{nome:'Dona Cida',cor:'#c23a28',pele:'#a86f4c',cab:'#2b1a12',est:'coque',sob:'f',rosto:{feminino:.6,robusto:.35},larg:1.13,omb:.94,alt:.93,baixoCor:'#6b2a3a',at:[26,-15.5],ad:1,avental:1},
 jorge:{nome:'Seu Jorge',cor:'#2f7d3b',pele:'#e0ab84',cab:'#8a8a8a',est:'careca',sob:'g',rosto:{robusto:.7,idoso:.5},larg:1.18,bigode:1,baixoCor:'#4a3f36',at:[28,-72],ad:1,avental:1},
 rosa:{nome:'Tia Rosa',cor:'#c2456f',pele:'#8d5a3b',cab:'#22140e',est:'cacheado2',sob:'f',rosto:{feminino:.7,robusto:.2},larg:1.07,omb:.93,alt:.93,laco:1,baixoCor:'#f3b52f',at:[29,29],ad:1,saia:1},
 marta:{nome:'Dona Marta',cor:'#5a4b9c',pele:'#f0cdb0',cab:'#b9b9c4',est:'coque',sob:'f',rosto:{feminino:.5,idoso:.7},larg:.96,omb:.94,alt:.95,cachecol:1,ac2:'#c9873a',baixoCor:'#3a3560',at:[54,-72],ad:1,saia:1,oc:1},
 teo:{nome:'Mestre Téo',cor:'#35506b',pele:'#6f4630',cab:'#1a1a1a',est:'careca',sob:'g',rosto:{robusto:.8},larg:1.13,barba:1,baixoCor:'#2b3a4d',at:[91,-15],ad:1},
 nair:{nome:'Vó Nair',cor:'#7a5aa8',pele:'#d9a27a',cab:'#e6e6ea',est:'coque',sob:'f',rosto:{feminino:.4,idoso:1},larg:1.05,omb:.92,alt:.88,cachecol:1,ac2:'#e8a0b8',baixoCor:'#4b3a6b',at:[-33,47],ad:1,saia:1,oc:1},
 beto:{nome:'Carteiro Beto',cor:'#e0a92a',pele:'#c98d62',cab:'#2b1a12',est:'curto',sob:'m',rosto:{},larg:.97,bolsa:'#7a4a2a',baixoCor:'#28406b',at:[-13,52],ad:1,bone:1},
 lia:{nome:'Lia do cinema',cor:'#a02848',pele:'#e8b48c',cab:'#c2442b',est:'comprido',sob:'f',iris:'#4f8a4a',rosto:{feminino:.9},larg:.93,omb:.92,alt:.96,baixoCor:'#2b2733',at:[84,-72],ad:1},
 iris:{nome:'Íris, guarda do parque',cor:'#4b7a2a',pele:'#b57b54',cab:'#2a1710',est:'comprido',sob:'f',rosto:{feminino:.8},larg:.96,omb:.94,alt:.96,bolsa:'#8a5a2b',baixoCor:'#6b5a3a',at:[47,58],ad:1,bone:1},
 dede:{nome:'Dedé da loja',cor:'#0f7a86',pele:'#7b4d33',cab:'#e0b53a',est:'topete',sob:'m',rosto:{feminino:.3},larg:.96,jaq:1,ac2:'#e05a8a',escuro:1,baixoCor:'#2b2733',at:[70,-15],ad:1},
 caramelo:{nome:'Caramelo',cor:'#a5642a',dog:1,ano:3}
};
/* lugares: x, z, raio */
const P={portao:[-60,-13,5],patio:[-62,-29,9],quadra:[-74,-88,9],sala:[-38,-48,3],recreio:[-28,-84,9],
 erick:[-90,48,4],victor:[-60,48,4],nair:[-30,48,5],silva:[-90,72,4],ezio:[-60,72,4],vizinho:[-30,72,5],casas:[-60,60,20],
 lanchonete:[26,-13,5],sorveteria:[48,-13,5],loja:[70,-13,6],oficina:[94,-13,6],mercado:[28,-69,6],livraria:[54,-69,7],cinema:[84,-69,7],
 coreto:[36,36,9],lago:[47,72,7],trilha:[92,42,9],mirante:[98,98,4],parque:[56,38,18]};
const NOMES={portao:'Portão da escola',patio:'Pátio',quadra:'Quadra',sala:'Sala de aula',recreio:'Parquinho da escola',erick:'Casa do Erick',victor:'Casa do Victor',silva:'Casa do Silva',ezio:'Casa do Ezio',nair:'Casa da Vó Nair',vizinho:'Casa do vizinho',casas:'Vizinhança',lanchonete:'Lanchonete da Cida',sorveteria:'Sorveteria',loja:'Loja do Dedé',oficina:'Oficina do Téo',mercado:'Mercado do Jorge',livraria:'Livraria da Marta',cinema:'Cinema',coreto:'Coreto do parque',lago:'Beira do lago',trilha:'Trilha',mirante:'Mirante',parque:'Parque'};
const ITENS={bone:['Boné',30],oculos:['Óculos escuros',25],fone:['Fone de ouvido',45],cachecol:['Cachecol',20],coroa:['Coroa dourada',120]};

const $=i=>document.getElementById(i), {sin,cos,atan2,hypot,PI,min,max,abs,random,floor,round}=Math;
const clamp=(v,a,b)=>max(a,min(b,v)), lerp=(a,b,t)=>a+(b-a)*t, pick=a=>a[floor(random()*a.length)];
let sem=7; const rnd=()=>{sem=(sem*16807)%2147483647;return sem/2147483647}; // aleatório fixo do cenário
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');

/* ===== CENA ===== */
const TOUCH=matchMedia('(pointer:coarse)').matches;
const renderer=new THREE.WebGLRenderer({canvas:$('c'),antialias:true,powerPreference:'high-performance'});
let pr=min(devicePixelRatio||1,TOUCH?1.5:1.75);renderer.setPixelRatio(pr);
renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;
const scene=new THREE.Scene();scene.fog=new THREE.Fog('#bfe3ee',70,250);
const cam=new THREE.PerspectiveCamera(58,1,.3,600);
const hemi=new THREE.HemisphereLight('#fff','#d2bd95',1.6);scene.add(hemi);
const sol=new THREE.DirectionalLight('#fff',2.6);sol.castShadow=true;scene.add(sol,sol.target);
sol.shadow.mapSize.set(TOUCH?1024:2048,TOUCH?1024:2048);
Object.assign(sol.shadow.camera,{left:-48,right:48,top:48,bottom:-48,near:1,far:260});sol.shadow.bias=-.0006;sol.shadow.normalBias=.06;
const poste=new THREE.PointLight('#ffcf80',0,26,1.4);scene.add(poste);
let campo=0,emPapo=false;const resize=()=>{const w=innerWidth,h=innerHeight;renderer.setSize(w,h,false);cam.aspect=w/h;cam.fov=w<h?68:58;campo=0;cam.updateProjectionMatrix()};
addEventListener('resize',resize);resize();

/* ===== GEOMETRIA EM LOTE: tudo que é fixo vira poucas malhas ===== */
const GEO={box:new THREE.BoxGeometry(1,1,1),cyl:new THREE.CylinderGeometry(1,1,1,10),cyl2:new THREE.CylinderGeometry(.72,1,1,9),cone:new THREE.ConeGeometry(1,1,8),
 ico:new THREE.IcosahedronGeometry(1,1),bola:new THREE.SphereGeometry(1,14,10),disco:new THREE.CylinderGeometry(1,1,1,24),toro:new THREE.TorusGeometry(1,.09,6,20),caps:new THREE.CapsuleGeometry(1,1,3,8)};
{const g=new THREE.BufferGeometry(),a=[-.5,0,.5],b=[.5,0,.5],c=[0,1,.5],d=[-.5,0,-.5],e=[.5,0,-.5],f=[0,1,-.5];
 g.setAttribute('position',new THREE.Float32BufferAttribute([a,b,c,e,d,f,b,e,f,b,f,c,d,a,c,d,c,f,a,d,e,a,e,b].flat(),3));g.computeVertexNormals();GEO.prisma=g}
const LISO=new Set(['bola','caps','cyl','cyl2','disco','toro']);
for(const k in GEO){const i=GEO[k].index?GEO[k].toNonIndexed():GEO[k];if(!LISO.has(k))i.computeVertexNormals();GEO[k]=i}
const _m=new THREE.Matrix4(),_q=new THREE.Quaternion(),_e=new THREE.Euler(),_v=new THREE.Vector3(),_s=new THREE.Vector3(),_n=new THREE.Matrix3(),_c=new THREE.Color();
class Lote{
 constructor(){this.p=[];this.n=[];this.c=[]}
 add(g,cor,x,y,z,sx=1,sy=1,sz=1,rx=0,ry=0,rz=0){
  g=GEO[g];_m.compose(_v.set(x,y,z),_q.setFromEuler(_e.set(rx,ry,rz)),_s.set(sx,sy,sz));_n.getNormalMatrix(_m);_c.set(cor);
  const p=g.attributes.position,n=g.attributes.normal,v=new THREE.Vector3();
  for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(_m);this.p.push(v.x,v.y,v.z);v.fromBufferAttribute(n,i).applyMatrix3(_n).normalize();this.n.push(v.x,v.y,v.z);this.c.push(_c.r,_c.g,_c.b)}
  return this}
 geo(){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(this.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(this.c,3));return g}
 mesh(mat=MAT,sombra=true){const m=new THREE.Mesh(this.geo(),mat);m.castShadow=m.receiveShadow=sombra;return m}
}
const MAT=new THREE.MeshLambertMaterial({vertexColors:true}), VIDRO=new THREE.MeshLambertMaterial({vertexColors:true,emissive:'#ffc766',emissiveIntensity:0});
const lotes={},vidro=new Lote(),caixas=[];
const L=(x,z)=>lotes[(x<0?'o':'l')+(z<0?'n':'s')]||(lotes[(x<0?'o':'l')+(z<0?'n':'s')]=new Lote());
const put=(g,cor,x,y,z,...r)=>L(x,z).add(g,cor,x,y,z,...r);
const col=(x,z,w,d,h,opt)=>{const b={x0:x-w/2,x1:x+w/2,z0:z-d/2,z1:z+d/2,h,...opt};caixas.push(b);return b};
const bloco=(cor,x,z,w,d,h,y=0)=>{put('box',cor,x,y+h/2,z,w,h,d);col(x,z,w,d,y+h)};
const jan=(x,y,z,w,h,d)=>{put('box','#fff7e2',x,y,z,w+(w>d?.35:.06),h+.35,d+(w>d?.06:.35));vidro.add('box','#6fb4cc',x,y,z,w+(w>d?0:.14),h,d+(w>d?.14:0))};

/* ===== CHÃO PINTADO (também vira o mapa) ===== */
const W=280,TX=TOUCH?2048:4096,chao=document.createElement('canvas');chao.width=chao.height=TX;
{const g=chao.getContext('2d'),k=TX/W;g.scale(k,k);g.translate(W/2,W/2);
 const ret=(c,x0,z0,x1,z1)=>{g.fillStyle=c;g.fillRect(x0,z0,x1-x0,z1-z0)};
 ret('#74b34a',-140,-140,140,140);
 for(let i=0;i<2600;i++){g.fillStyle=['#7dbd50','#6aa843','#83c257'][i%3];g.beginPath();g.ellipse(rnd()*280-140,rnd()*280-140,1+rnd()*4,.6+rnd()*2.5,rnd()*3,0,7);g.fill()}
 // calçadas e ruas
 const CAL='#d9cdb8',RUA='#5b6068';
 ret(CAL,-140,-9,140,9);ret(CAL,-9,-140,9,140);ret(CAL,9,-65,140,-55);ret(CAL,-140,55,-9,65);
 ret('#e6d3ac',-108,-106,-14,-12);ret('#e2d6c2',12,-34,110,-9);ret('#e2d6c2',12,-76,110,-65);
 g.strokeStyle='#0001';g.lineWidth=.12;for(let i=-140;i<140;i+=2.5){g.beginPath();for(const z of[-9,6])g.moveTo(i,z),g.lineTo(i,z+3);for(const x of[-9,6])g.moveTo(x,i),g.lineTo(x+3,i);g.stroke()}
 ret(RUA,-140,-6,140,6);ret(RUA,-6,-140,6,140);ret(RUA,6,-63,140,-57);ret(RUA,-140,57,-6,63);
 g.fillStyle='#ffd257';for(let i=-138;i<138;i+=6){if(abs(i+1.5)>8){g.fillRect(i,-.15,3,.3);g.fillRect(-.15,i,.3,3)}}
 g.fillStyle='#f3efe4';for(let i=-138;i<138;i+=6){if(i>9)g.fillRect(i,-60.1,3,.2);if(i<-12)g.fillRect(i,59.9,3,.2)}
 const faixa=(x,z,v)=>{g.fillStyle='#f6f1e4';for(let i=-5;i<5;i+=1.7)v?g.fillRect(x-1.7,z+i,3.4,.9):g.fillRect(x+i,z-1.7,.9,3.4)};
 faixa(-60,0,1);faixa(26,0,1);faixa(-11,0,1);faixa(11,0,1);faixa(70,0,1);faixa(0,-11);faixa(0,11);faixa(0,34);faixa(0,-44);
 // escola
 ret('#efe2c4',-90,-40,-32,-14);g.strokeStyle='#fff8';g.lineWidth=.3;
 ret('#2f7f86',-94,-102,-54,-74);ret('#c9683d',-92,-100,-56,-76);g.strokeStyle='#fff';g.strokeRect(-91,-99,34,22);g.beginPath();g.moveTo(-74,-99);g.lineTo(-74,-77);g.stroke();g.beginPath();g.arc(-74,-88,3.6,0,7);g.stroke();
 for(const s of[-1,1]){g.beginPath();g.arc(-74+17*s,-88,6,s>0?PI/2:-PI/2,s>0?PI*1.5:PI/2);g.stroke()}
 g.fillStyle='#f0cf82';g.beginPath();g.ellipse(-29,-86,12,13,0,0,7);g.fill();
 {const c=['#e4583f','#f3b52f','#2f7f86','#23894a'];for(let i=0;i<8;i++){ret(i%2?'#fff7e2':c[i/2],-74,-37+i*2,-71.5,-35+i*2)}}
 ret('#c78f5c',-46,-56,-30,-42);g.strokeStyle='#a8713f';g.lineWidth=.12;for(let z=-56;z<-42;z+=1){g.beginPath();g.moveTo(-46,z);g.lineTo(-30,z);g.stroke()}
 // casas: caminhos
 for(const x of[-90,-60,-30]){ret('#e0d2b8',x-1.4,42,x+1.4,55);ret('#e0d2b8',x-1.4,65,x+1.4,78);ret('#a8a59c',x+6,44,x+10,55)}
 // parque
 g.lineCap=g.lineJoin='round';const cam1=()=>{g.beginPath();g.moveTo(9,9);g.lineTo(36,36);g.quadraticCurveTo(44,56,46,72);g.moveTo(36,36);g.quadraticCurveTo(64,28,92,42);g.quadraticCurveTo(112,66,98,96);g.moveTo(9,36);g.lineTo(36,36);g.lineTo(36,9);g.moveTo(98,96);g.stroke();g.beginPath();g.ellipse(72,72,26.5,20.5,0,0,7);g.stroke()};
 g.strokeStyle='#c69a62';g.lineWidth=5;cam1();g.strokeStyle='#e8c78f';g.lineWidth=4;cam1();
 g.fillStyle='#e8c78f';g.beginPath();g.arc(36,36,12,0,7);g.fill();g.strokeStyle='#d0a468';g.lineWidth=.5;for(const r of[7,9.5,11.5]){g.beginPath();g.arc(36,36,r,0,7);g.stroke()}
 g.fillStyle='#ecd9a5';g.beginPath();g.ellipse(72,72,22,16,0,0,7);g.fill();g.fillStyle='#3f9fc0';g.beginPath();g.ellipse(72,72,20,14,0,0,7);g.fill();
}
const texChao=new THREE.CanvasTexture(chao);texChao.colorSpace=THREE.SRGBColorSpace;texChao.anisotropy=8;
{const m=new THREE.Mesh(new THREE.PlaneGeometry(W,W),new THREE.MeshLambertMaterial({map:texChao}));m.rotation.x=-PI/2;m.receiveShadow=true;scene.add(m);
 const f=new THREE.Mesh(new THREE.RingGeometry(120,560,40),new THREE.MeshLambertMaterial({color:'#6aa843'}));f.rotation.x=-PI/2;f.position.y=-.3;scene.add(f)}

/* ===== PLACAS ===== */
function placa(txt,x,y,z,w,h,ry,bg,fg='#fff7e2',sub){
 const c=document.createElement('canvas');c.width=512;c.height=round(512*h/w);const g=c.getContext('2d');g.fillStyle=bg;g.fillRect(0,0,512,c.height);g.strokeStyle=fg;g.lineWidth=8;g.strokeRect(12,12,488,c.height-24);
 g.fillStyle=fg;g.textAlign='center';g.textBaseline='middle';let s=c.height*(sub?.46:.6);do{g.font=`800 ${s}px "Baloo 2","Trebuchet MS",sans-serif`;s-=2}while(g.measureText(txt).width>450);
 g.fillText(txt,256,c.height*(sub?.4:.55));if(sub){g.font=`700 ${c.height*.2}px "Baloo 2","Trebuchet MS",sans-serif`;g.fillText(sub,256,c.height*.76)}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;
 const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshLambertMaterial({map:t,emissive:'#fff',emissiveMap:t,emissiveIntensity:.25}));m.position.set(x,y,z);m.rotation.y=ry;scene.add(m);return m}
const placaPe=(txt,x,z,ry,bg)=>{put('cyl','#7a5230',x,.92,z,.09,1.84,.09);put('box','#7a5230',x,2.3,z,3.3,1,.1,0,ry);placa(txt,x+sin(ry)*.07,2.3,z+cos(ry)*.07,3.1,.8,ry,bg)};

/* ===== CENÁRIO ===== */
let telhadoSala;
function cenario(){
 // --- Escola
 const AM='#f2c14e',TE='#c9512f',BR='#fff3d6';
 bloco(AM,-69,-49,38,14,8);put('box',TE,-69,8.3,-49,39.4,.7,15.4);put('box',BR,-69,4,-41.95,38.1,.5,.2);put('box','#2f7f86',-69,.5,-41.95,38.1,1,.2);
 for(const y of[2.4,6])for(let i=0;i<8;i++){const x=-85.5+i*4.7;if(y>5||abs(x+69)>3.6)jan(x,y,-42,2.6,1.8,.1);jan(x,y,-56,2.6,1.8,.1)}
 put('box',BR,-69,4.6,-40.4,9,.4,4);for(const s of[-4,4]){put('cyl',BR,-69+s,2.3,-38.8,.28,4.6,.28);col(-69+s,-38.8,.5,.5,4.5)}
 put('box','#7a4326',-69,1.7,-41.9,3.4,3.4,.2);put('prisma',TE,-69,8.6,-44,12,3.4,5);
 placa('Escola Anos Dourados',-69,5.8,-41.2,11,1.7,0,'#12443d');placa('1987',-69,9.8,-41.45,2.6,1.2,0,'#c9512f');
 // corredor coberto
 put('box',TE,-48,4.4,-49,4.4,.3,14);
 // sala de aula
 const par=(x,z,w,d)=>{put('box',AM,x,2,z,w,4,d);col(x,z,w,d,4)};
 par(-38,-56,16.4,.4);par(-46,-49,.4,14);par(-30,-49,.4,14);par(-42.8,-42,6.6,.4);par(-33.2,-42,6.6,.4);put('box',AM,-38,3.6,-42,3,.8,.4);
 jan(-42.8,2.2,-42,3,1.6,.45);jan(-33.2,2.2,-42,3,1.6,.45);
 put('box','#12443d',-38,2.2,-55.7,7,2.1,.14);put('box','#b9793f',-38,1.1,-55.65,7.2,.14,.3);placa('Hoje: amizade',-38,2.3,-55.6,5,1.3,0,'#12443d');
 bloco('#8a5530',-33.5,-53,2.4,1.1,1);
 for(const z of[-50.5,-47.5,-44.8])for(const x of[-44,-41.4,-34.6,-32]){put('box','#d99a55',x,.72,z,1.2,.1,.8);put('box','#2f7f86',x,.35,z,.9,.7,.1);put('box','#c9512f',x,.4,z+.8,.6,.1,.5);col(x,z,1.2,.8,.77)}
 {const t=new Lote();t.add('box',TE,-38,4.2,-49,17.4,.5,15);t.add('box',BR,-38,4,-42.2,17,.3,.2);telhadoSala=t.mesh();scene.add(telhadoSala)}
 placaPe('Sala de aula',-34.6,-39.6,0,'#12443d');
 // muros
 const muro=(x0,z0,x1,z1)=>{const w=max(.5,abs(x1-x0)),d=max(.5,abs(z1-z0)),x=(x0+x1)/2,z=(z0+z1)/2;bloco('#f6dfae',x,z,w,d,1);put('box',TE,x,1.07,z,w+.15,.16,d+.15)};
 muro(-108,-14,-65,-14);muro(-55,-14,-14,-14);muro(-14,-14,-14,-56);muro(-14,-64,-14,-106);muro(-108,-14,-108,-106);muro(-108,-106,-14,-106);
 for(const x of[-65,-55])bloco(TE,x,-14,1.2,1.2,3.6);put('box','#12443d',-60,4,-14,11.4,1.1,.5);placa('Bem-vindos',-60,4,-13.7,8,.95,0,'#12443d');
 // mastro
 put('cyl','#ddd',-82,4,-24,.08,8,.08);put('box','#1f9d4c',-80.8,7.2,-24,2.4,1.5,.06);put('box','#ffd52e',-80.8,7.2,-24,1,1,.09,0,0,PI/4);put('disco','#1d3f94',-80.8,7.2,-24,.36,.12,.36,PI/2);
 // quadra
 for(const s of[-1,1]){const x=-74+17*s;for(const z of[-91,-85]){put('cyl','#fff',x,1.2,z,.1,2.4,.1);col(x,z,.2,.2,2.4)}put('cyl','#fff',x,2.4,-88,.1,6,.1,PI/2);
  for(let i=0;i<=6;i++)put('box','#fff',x+1.1*s,1.2,-91+i,.03,2.3,.03);for(let i=0;i<5;i++)put('box','#fff',x+1.1*s,.4+i*.5,-88,.03,.03,6)}
 for(let i=0;i<3;i++){const z=-102.6-i*.1;put('box',['#e4583f','#f3b52f','#2f7f86'][i],-74,.3+i*.45,-102.4-i*.9,26,.45,.9);col(-74,-102.4-i*.9,26,.9,.5+i*.45)}
 placaPe('Quadra',-59,-72.6,0,'#c9512f');
 // parquinho
 bloco('#e4583f',-34,-90,2,2,1.6);put('prisma','#f3b52f',-34,3.4,-90,2.6,1.2,2.6);for(const a of[-.9,.9])for(const b of[-.9,.9])put('cyl','#2f7f86',-34+a,1.8,-90+b,.08,3.4,.08);
 put('box','#f3b52f',-31.6,.85,-90,3.6,.12,1.2,0,0,-.46);
 for(const s of[-2.4,2.4])put('cyl','#2f7f86',-25+s,1.4,-92,.1,2.8,.1);put('cyl','#2f7f86',-25,2.8,-92,.09,5,.09,0,0,PI/2);
 for(const s of[-1.1,1.1]){put('box','#7a4326',-25+s,.6,-92,.8,.08,.4);for(const r of[-.35,.35])put('box','#555',-25+s+r,1.7,-92,.03,2.2,.03)}
 put('box','#e4583f',-24,.6,-80,5,.14,.5,0,.4,.16);put('cone','#2f7f86',-24,.3,-80,.4,.6,.4);
 placaPe('Parquinho',-20,-72.6,0,'#23894a');
 // --- Casas
 const casa=(x,z,cor,tel,s,nome)=>{ // s=1 frente para +z
  bloco(cor,x,z,14,10,4.4);put('prisma',tel,x,4.4,z,16,3.4,11.6);put('box','#fff3d6',x,4.4,z,14.6,.25,10.6);
  const f=z+5*s;put('box','#7a4326',x,1.3,f,1.7,2.6,.14);put('box',tel,x,2.95,f+.9*s,3.4,.2,2);for(const a of[-1.5,1.5])put('cyl','#fff3d6',x+a,1.45,f+1.7*s,.1,2.9,.1);
  jan(x-4.4,1.9,f,2.4,1.6,.1);jan(x+4.4,1.9,f,2.4,1.6,.1);put('box','#c9512f',x-4.4,.85,f+.3*s,2.6,.35,.5);for(let i=0;i<5;i++)put('ico',['#ff7a9a','#ffd23e','#fff'][i%3],x-5.4+i*.5,1.14,f+.3*s,.2,.2,.2);
  put('box',tel,x+4,6.6,z-2*s,1,2.6,1);
  for(const a of[-1,1])bloco('#fff3d6',x+a*4.9-(a>0?1:0),z+16.6*s,a>0?4.4:6.4,.25,.75);
  put('box',cor,x-2.2,1.1,z+16.4*s,.5,.6,.7);put('cyl','#7a5230',x-2.2,.5,z+16.4*s,.06,1,.06);placaPe(nome,x-5,z+14.8*s,s>0?0:PI,'#12443d')};
 casa(-90,38,'#f08a70','#8f3426',1,'Erick');casa(-60,38,'#7fb2e0','#2f4f8c',1,'Victor');casa(-30,38,'#c9a7e0','#6b4694',1,'Vó Nair');
 casa(-90,82,'#93cf92','#2f6b3b',-1,'Silva');casa(-60,82,'#f5c067','#a85a1c',-1,'Ezio');casa(-30,82,'#f3e3c0','#8a5a3a',-1,'Vizinho');
 // --- Comércio
 const loja=(x,z,w,d,h,cor,tol,nome)=>{bloco(cor,x,z,w,d,h);put('box','#fff3d6',x,h+.2,z,w+.6,.5,d+.6);const f=z+d/2;
  put('box','#7a4326',x+w*.28,1.35,f,2,2.7,.14);jan(x-w*.16,1.6,f,w*.44,2,.1);
  const n=round(w/1.1);for(let i=0;i<n;i++)put('box',i%2?'#fff7e2':tol,x-w/2+(i+.5)*w/n,3.15,f+.85,w/n,.12,2,.38);
  placa(nome,x,h-.95,f+.12,min(w-1.5,11),1.5,0,tol);for(const s of[-1,1])for(let y=2;y<h-2;y+=3)jan(x+s*w/2,y,z,.1,1.6,3)};
 loja(26,-24,16,12,5.6,'#f08a70','#c23a28','Lanchonete da Cida');loja(48,-24,13,12,5.2,'#f7b7cf','#b83a6e','Sorveteria');loja(70,-24,16,12,6.4,'#7fd0d0','#0f7a86','Loja do Dedé');loja(94,-24,18,12,6,'#aab4bd','#35506b','Oficina do Téo');
 loja(28,-82,22,14,6.4,'#a9d58a','#2f7d3b','Mercado do Jorge');loja(54,-82,16,14,7,'#d6b98c','#5a4b9c','Livraria da Marta');loja(84,-82,24,16,10,'#d8573f','#7a1d36','Cinema');
 // letreiro do cinema
 for(let i=0;i<14;i++)vidro.add('bola','#ffe08a',73.6+i*1.6,7.6,-73.8,.2,.2,.2);
 // mesas, caixotes, carro na oficina, sorvete
 for(const [x,z] of[[19.5,-13.5],[32.5,-13.5],[44,-13.5],[52,-13.5]]){put('disco','#fff7e2',x,.8,z,.8,.08,.8);put('cyl','#555',x,.4,z,.07,.8,.07);put('cone',x>40?'#ff8fb3':'#e4583f',x,2.5,z,1.7,.7,1.7);put('cyl','#fff',x,1.5,z,.05,2.2,.05);col(x,z,1,1,.85);for(const a of[-1.2,1.2])put('cyl','#b9793f',x+a,.25,z,.28,.5,.28)}
 for(let i=0;i<4;i++){const x=20+i*1.5;put('box','#b9793f',x,.4,-73.6,1.3,.8,1.1);for(let j=0;j<5;j++)put('ico',['#e4583f','#ff9d2e','#7cc142','#ffd23e'][i],x-.4+j*.2,.9,-73.6+(j%2)*.3,.2,.2,.2)}col(22.2,-73.6,6,1.1,.85);
 put('cone','#d99a55',48,6.6,-22,.9,2.6,.9,PI);put('bola','#fff',48,8.2,-22,1,1,1);put('bola','#ff8fb3',48,9.2,-22,.75,.75,.75);
 for(const s of[0,.45])put('toro','#2b2b2b',86,.3+s,-15,.55,.55,1.9,PI/2);
 placaPe('Comércio',13,-11,0,'#7a1d36');
 // --- Parque
 const CX=36,CZ=36;put('disco','#fff3d6',CX,.2,CZ,5,.4,5);col(CX,CZ,9,9,.4);
 for(let i=0;i<8;i++){const a=i*PI/4+PI/8;put('cyl','#fff',CX+cos(a)*4.4,2.2,CZ+sin(a)*4.4,.14,3.8,.14);put('box','#fff',CX+cos(a+PI/8)*4.1,.0+(i==2||i==6?-1:1),CZ+sin(a+PI/8)*4.1,3,.1,.1,0,-(a+PI/8)+PI/2)}
 put('cone','#c9512f',CX,5.2,CZ,5.8,2.4,5.8);put('disco','#fff3d6',CX,3.86,CZ,5.2,.25,5.2);put('bola','#ffc933',CX,6.6,CZ,.35,.35,.35);
 placaPe('Parque',15,11.5,PI/4*0,'#23894a');placaPe('Área de encontro',29,46,0,'#c9512f');placaPe('Trilha',84,34,-PI/2*0,'#23894a');placaPe('Lago',43.5,66,-PI/2,'#2a67c9');placaPe('Mirante',89,97,-PI/2,'#7a1d36');
 for(let i=0;i<9;i++)put('box','#a8713f',51+i*1.6,.32,72,1.45,.14,3.2);col(57.5,72,15,3.2,.4);for(let i=0;i<5;i++)for(const s of[-1.6,1.6])put('cyl','#7a5230',51+i*3.2,.5,72+s,.12,1.6,.12);
 for(let i=0;i<4;i++){const r=6.5-i*1.4;put('disco',['#a59a86','#b8ad97','#cabfa8','#dcd2bb'][i],98,.25+i*.5,98,r,.5,r);col(98,98,r*1.7,r*1.7,.5*(i+1))}
 put('cyl','#7a5230',98,3.1,96.6,.07,2.2,.07);put('cyl','#2f4f8c',98,2.9,98.6,.18,1.4,.18,1.1);put('cyl','#555',98,2.4,98.6,.06,.8,.06);
 // carrinho de pipoca
 put('box','#e4583f',26.5,1,29,1.6,1.1,1);put('box','#fff7e2',26.5,2.5,29,1.8,.2,1.2);vidro.add('box','#ffe9a8',26.5,1.95,29,1.4,.8,.8);for(const s of[-.5,.5])put('toro','#333',26.5+s,.4,29.55,.4,.4,1);col(26.5,29,1.6,1,2.4);
 // bancos
 const banco=(x,z,r)=>{put('box','#b9793f',x,.5,z,2.2,.12,.6,0,r);put('box','#b9793f',x-sin(r)*.3,.95,z-cos(r)*.3,2.2,.5,.1,0,r);for(const s of[-.8,.8])put('box','#444',x+cos(r)*s,.25,z-sin(r)*s,.12,.5,.5,0,r);col(x,z,abs(cos(r))>.5?2.2:.7,abs(cos(r))>.5?.7:2.2,.56)};
 [[28,40,PI/2],[44,33,-PI/2],[45,42,-PI/2],[33,26,0],[43,78,PI/2],[43.5,62,PI/2],[72,95,PI],[60,50,0],[84,48,0],[104,60,-PI/2],[-76,-31,0],[-62,-39,0],[-54,-33,0],[-40,-37,0],[-18,-90,-PI/2],[60,-13.5,0],[82,-13.5,0],[68,-73,0]].forEach(b=>banco(...b));
 // postes
 for(let i=0;i<30;i++){}
 const lamp=(x,z)=>{put('cyl','#2d3b3a',x,2.3,z,.09,4.6,.09);put('box','#2d3b3a',x,4.75,z,.5,.12,.5);vidro.add('ico','#fff2c4',x,4.5,z,.26,.26,.26);postes.push([x,z]);col(x,z,.3,.3,4.5)};
 for(let i=-105;i<=105;i+=21){if(abs(i)>10){lamp(i,7.4);lamp(i,-7.4);lamp(7.4,i)}}
 for(let i=-100;i<=-20;i+=20)lamp(i,56);for(let i=20;i<=105;i+=21)lamp(i,-65.6);[[42,44],[30,42],[48,64],[64,31],[90,50],[92,92],[-46,-30],[-78,-30],[-95,-88],[-53,-88],[-40,-88]].forEach(p=>lamp(...p));
 // --- Árvores
 const livre=(x,z,r)=>{for(const b of caixas)if(x>b.x0-r&&x<b.x1+r&&z>b.z0-r&&z<b.z1+r)return false;
  if(abs(x)<10+r&&abs(z)<141||abs(z)<9+r||(x>9&&abs(z+60)<8+r)||(x<-9&&abs(z-60)<6+r))return false;
  const e=((x-72)/(28+r))**2+((z-72)/(22+r))**2;if(e<1)return false;if(hypot(x-36,z-36)<13+r)return false;
  for(const k in P)if(hypot(x-P[k][0],z-P[k][1])<4.5+r)return false;
  if(x>0&&z>0){const d=g=>{for(let t=0;t<=1;t+=.05){const[a,b,c]=g,u=1-t;if(hypot(u*u*a[0]+2*u*t*b[0]+t*t*c[0]-x,u*u*a[1]+2*u*t*b[1]+t*t*c[1]-z)<3+r)return true}};
   if(d([[9,9],[22,22],[36,36]])||d([[36,36],[64,28],[92,42]])||d([[92,42],[112,66],[98,96]])||d([[9,36],[20,36],[36,36]])||d([[36,9],[36,20],[36,36]])||d([[36,36],[44,56],[46,72]]))return false}
  if(x<-14&&z<-14&&z>-106&&x>-108&&(x>-93&&x<-54&&z<-73||z>-41&&x>-92&&x<-32||x>-50&&x<-30&&z>-60))return false;
  if(z>9&&z<111&&x<-9)for(const c of[-90,-60,-30])if(abs(x-c)<3)return false;return true};
 const VER=['#4f9a3a','#5fae3f','#3f8a45','#79b843','#8fc24a'];
 const arv=(x,z,k,s,c)=>{put('cyl2','#80522f',x,1.1*s,z,.26*s,2.2*s,.26*s);
  if(k<.55){put('ico',c,x,3.2*s,z,1.7*s,1.5*s,1.7*s,0,k*9);put('ico',c,x+.9*s,2.7*s,z+.3*s,1.05*s,.9*s,1.05*s);put('ico',c,x-.8*s,2.8*s,z-.5*s,1.1*s,1*s,1.1*s)}
  else if(k<.8){for(let i=0;i<3;i++)put('cone','#2f7a4a',x,(2.2+i*1.15)*s,z,(1.7-i*.42)*s,1.8*s,(1.7-i*.42)*s)}
  else{put('ico',k<.9?'#ffb52e':'#e889b8',x,3.2*s,z,1.8*s,1.35*s,1.8*s,0,k*9);put('ico',k<.9?'#ffc84f':'#f2a4cb',x+.7*s,3.6*s,z-.4*s,1.1*s,.9*s,1.1*s)}};
 let n=0;for(let i=0;i<2500&&n<95;i++){const x=12+rnd()*110,z=12+rnd()*110;if(livre(x,z,.6)){arv(x,z,rnd(),.85+rnd()*.7,VER[floor(rnd()*5)]);col(x,z,.6,.6,4);n++}}
 n=0;for(let i=0;i<1500&&n<60;i++){const x=-12-rnd()*108,z=rnd()<.6?12+rnd()*108:-12-rnd()*108;if(livre(x,z,.6)){arv(x,z,rnd()*.95,.8+rnd()*.6,VER[floor(rnd()*5)]);col(x,z,.6,.6,4);n++}}
 n=0;for(let i=0;i<400&&n<16;i++){const x=12+rnd()*108,z=-38-rnd()*14;if(livre(x,z,.6)){arv(x,z,rnd(),.8+rnd()*.5,VER[floor(rnd()*5)]);col(x,z,.6,.6,4);n++}}
 for(let i=0;i<190;i++){const a=rnd()*7,r=133+rnd()*40,x=clamp(cos(a)*r*1.3,-175,175),z=clamp(sin(a)*r*1.3,-175,175);if(max(abs(x),abs(z))>128&&min(abs(x),abs(z))>9)arv(x,z,rnd()*.8,1+rnd(),VER[floor(rnd()*5)])}
 for(let i=0;i<520;i++){const x=rnd()*250-125,z=rnd()*250-125;if(livre(x,z,-.4)){if(i%2)put('cone','#5d9c3b',x,.2,z,.12,.5,.12);else{put('cyl','#5d9c3b',x,.18,z,.03,.36,.03);put('ico',['#fff','#ffd23e','#ff7a9a','#b98ae8'][i%4+ (i%8>3?1:0)]||'#fff',x,.4,z,.13,.1,.13)}}}
 for(let i=0;i<14;i++){const a=i/14*PI*2,r=300+rnd()*40;put('ico',i%2?'#5f9a55':'#74a861',cos(a)*r,-18,sin(a)*r,70+rnd()*40,40+rnd()*42,70+rnd()*30,0,rnd()*3)}
 for(let i=0;i<26;i++){const a=rnd()*7,r=.96+rnd()*.08;const x=72+cos(a)*20.5*r,z=72+sin(a)*14.5*r;if(abs(z-72)>3)put('ico','#a59a86',x,.15,z,.4+rnd()*.5,.35,.4+rnd()*.5,0,rnd()*3)}
}
const postes=[];

/* céu */
const ceuU={topo:{value:new THREE.Color()},base:{value:new THREE.Color()},sd:{value:new THREE.Vector3()},sc:{value:new THREE.Color()}};
const ceu=new THREE.Mesh(new THREE.SphereGeometry(500,24,16),new THREE.ShaderMaterial({uniforms:ceuU,side:THREE.BackSide,depthWrite:false,fog:false,
 vertexShader:'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'varying vec3 d;uniform vec3 topo,base,sd,sc;void main(){vec3 n=normalize(d);float h=clamp(n.y*1.6+.02,0.,1.);vec3 c=mix(base,topo,pow(h,.7));float s=max(dot(n,sd),0.);c+=sc*(pow(s,8.)*.25+smoothstep(.9965,.9975,s)*.9);gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}'}));
ceu.renderOrder=-1;scene.add(ceu);
const estrelas=(()=>{const p=[];for(let i=0;i<500;i++){const a=random()*7,y=.08+random()*.92,r=sqrt1(y);p.push(cos(a)*r*470,y*470,sin(a)*r*470)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));const m=new THREE.Points(g,new THREE.PointsMaterial({color:'#fff',size:2.2,sizeAttenuation:false,transparent:true,opacity:0,fog:false,depthWrite:false}));scene.add(m);return m})();
function sqrt1(y){return Math.sqrt(1-y*y)}
const matNuvem=new THREE.MeshLambertMaterial({vertexColors:true,fog:false,emissive:'#fff',emissiveIntensity:.25}),nuvens=[];
for(let i=0;i<11;i++){const l=new Lote();for(let j=0;j<5;j++)l.add('ico','#fff',(j-2)*7+random()*3,random()*3,random()*5,6+random()*4,3.4+random()*2,5+random()*3);const m=l.mesh(matNuvem,false);m.position.set(random()*500-250,70+random()*30,random()*500-250);scene.add(m);nuvens.push(m)}
const agua=new THREE.Mesh(new THREE.CircleGeometry(1,40),new THREE.MeshPhongMaterial({color:'#3fa3c8',shininess:90,specular:'#fff',transparent:true,opacity:.86}));agua.scale.set(20,14,1);agua.rotation.x=-PI/2;agua.position.set(72,.1,72);agua.receiveShadow=true;scene.add(agua);
const patos=[];for(let i=0;i<5;i++){const l=new Lote();l.add('bola','#fff',0,.2,0,.3,.22,.45);l.add('bola',i%2?'#2f7a4a':'#fff',0,.55,.32,.17,.17,.17);l.add('cone','#ff9d2e',0,.53,.52,.07,.2,.07,PI/2);const m=l.mesh();scene.add(m);patos.push(m)}

/* ===== PERSONAGENS ===== */
//@@BONECOS
const chars={};
function criar(id,cfg,x,z){const ch={id,cfg,g:new THREE.Group(),x,z,y:0,vy:0,ang:0,vel:0,fase:random()*9,path:null,din:20,ac:{},act:'',esp:random()*4,on:true,chao:true,malhas:{},vida:random()*5};scene.add(ch.g);chars[id]=ch;return ch}

/* ===== ITENS ===== */
const COLEGAS=[['#e4583f','#e8b48c','#4a2c1a','curto','m'],['#2a67c9','#8d5a3b','#1c1310','cacheado2','f'],['#f3b52f','#c98d62','#2a1710','coque','f'],['#23894a','#f0c9a4','#b5652c','franja','m'],['#7a5aa8','#6f4630','#15100d','cacheado','g'],['#e8709a','#dba77d','#8a5a2b','comprido','f']];let nCol=0;
function itemMesh(k){
 if(k=='crianca'){const[cor,pele,cab,est,sob]=COLEGAS[nCol++%6],m=estatua({cor,pele,cab,est,sob,ano:0,rosto:sob=='f'?{feminino:.7}:{}},'comemorar',.3+random()*.3,{ano:min(G0.ano,3)});m.viva=1;return m}
 if(k=='filhote'){const m=estatua({dog:1,cor:'#c98544'},'sentar',random(),{filhote:1});m.viva=1;return m}
 const l=new Lote(),a=(...x)=>l.add(...x);
 ({giz:()=>a('cyl','#ffc933',0,0,0,.09,.6,.09,0,0,.5),lancheira:()=>{a('box','#e4583f',0,0,0,.6,.42,.28);a('toro','#ffd23e',0,.24,0,.14,.14,.6)},flor:()=>{a('cyl','#3f8a45',0,-.2,0,.03,.5,.03);for(let i=0;i<6;i++)a('bola','#ff7a9a',cos(i)*.15,.12,sin(i)*.15,.11,.06,.11);a('bola','#ffd23e',0,.15,0,.08,.08,.08)},
 gude:()=>a('bola','#3f9fe0',0,0,0,.18,.18,.18),folha:()=>a('bola','#ff9d2e',0,0,0,.28,.05,.17,.4),pacote:()=>{a('box','#d9a05f',0,0,0,.42,.5,.3);a('box','#fff7e2',0,.05,.16,.26,.2,.02)},letra:()=>{a('box','#ff5d47',0,0,0,.1,.55,.1,0,0,.35);a('box','#ff5d47',.18,0,0,.1,.55,.1,0,0,-.35)},
 figurinha:()=>{a('box','#ffd23e',0,0,0,.36,.5,.03);a('bola','#2a67c9',0,.03,.02,.12,.14,.03)},parafuso:()=>{a('cyl','#8c98a3',0,-.1,0,.07,.4,.07);a('disco','#6b7680',0,.14,0,.18,.12,.18)},vareta:()=>a('cyl','#a8713f',0,0,0,.05,.9,.05,0,0,.7),
 estrela:()=>{for(let i=0;i<5;i++)a('cone','#ffc933',sin(i*1.2566)*.17,cos(i*1.2566)*.17,0,.13,.3,.08,0,0,-i*1.2566);a('bola','#ffc933',0,0,0,.17,.17,.09)},lata:()=>{a('cyl','#d23c25',0,0,0,.14,.4,.14);a('cyl','#ddd',0,.21,0,.12,.04,.12)},livro:()=>{a('box','#2a67c9',0,0,0,.42,.56,.14);a('box','#fff7e2',.03,0,0,.4,.5,.1)},
 osso:()=>{a('cyl','#fff7e2',0,0,0,.06,.4,.06,0,0,1.57);for(const s of[-1,1])for(const t of[-1,1])a('bola','#fff7e2',.22*s,.06*t,0,.09,.09,.09)},chave:()=>{a('toro','#ffc933',0,.16,0,.13,.13,.5);a('box','#ffc933',0,-.1,0,.07,.4,.05);a('box','#ffc933',.09,-.24,0,.14,.06,.05)},caixa:()=>{a('box','#c98f52',0,0,0,.62,.5,.5);a('box','#fff0c4',0,0,0,.12,.52,.52)},
 moeda:()=>a('disco','#ffc933',0,0,0,.24,.06,.24,1.57),bandeira:()=>{for(let i=0;i<3;i++)a('cone',['#e4583f','#ffd23e','#2a67c9'][i],-.3+i*.3,0,0,.15,.36,.02,PI);a('box','#fff',0,.19,0,1,.03,.03)},fruta:()=>{a('bola','#e4583f',0,0,0,.22,.21,.22);a('cyl','#6b4326',0,.25,0,.02,.14,.02)},lanterna:()=>{a('cyl','#2f4f8c',0,0,0,.09,.45,.09,0,0,1.2);a('cyl','#ffe08a',.24,.08,0,.14,.12,.14,0,0,1.2)},
 papel:()=>a('box','#fff',0,0,0,.42,.54,.02),cabo:()=>{for(let i=0;i<3;i++)a('toro','#222',0,-.08+i*.08,0,.25,.25,.8,PI/2)},nota:()=>{a('bola','#1c2b28',-.08,-.2,0,.13,.1,.08);a('box','#1c2b28',.03,.08,0,.04,.56,.04);a('box','#1c2b28',.13,.3,0,.22,.1,.04)},pneu:()=>{for(let i=0;i<3;i++)a('toro','#2b2b2b',0,0,-.07+i*.07,.32,.32,1.6)},
 carta:()=>{a('box','#fff7e2',0,0,0,.6,.4,.04);a('bola','#d23c25',0,0,.03,.07,.07,.03)},sorvete:()=>{a('cone','#d99a55',0,-.15,0,.13,.45,.13,PI);a('bola','#ff8fb3',0,.16,0,.18,.18,.18)}}[k]||(()=>a('ico','#ffc933',0,0,0,.25,.25,.25)))();
 const m=l.mesh();return m}

/* ===== NAVEGAÇÃO (grade + A*) ===== */
const NG=126,NC=2,NB=new Uint8Array(NG*NG),cel=v=>clamp(floor((v+NG+1)/NC),0,NG-1),cen=i=>-NG+i*NC;
const noLago=(x,z,m=0)=>((x-72)/(20+m))**2+((z-72)/(14+m))**2<1&&!(x<65&&abs(z-72)<1.7);
function navegar(){for(let j=0;j<NG;j++)for(let i=0;i<NG;i++){const x=cen(i),z=cen(j);let b=noLago(x,z,.5)?1:0;if(!b)for(const c of caixas)if(c.h>.55&&x>c.x0-.5&&x<c.x1+.5&&z>c.z0-.5&&z<c.z1+.5){b=1;break}NB[j*NG+i]=b}
 // muro fino entre duas células livres: fecha uma delas
 for(let j=1;j<NG-1;j++)for(let i=1;i<NG-1;i++)if(!NB[j*NG+i])for(const[a,b]of[[1,0],[0,1]]){if(NB[(j+b)*NG+i+a])continue;const x=cen(i)+a,z=cen(j)+b;if(caixas.some(c=>c.h>.55&&x>c.x0-.3&&x<c.x1+.3&&z>c.z0-.3&&z<c.z1+.3)){NB[j*NG+i]=1;break}}
 // só vale o que se alcança a pé
 const vis=new Uint8Array(NG*NG),f=[cel(0)*NG+cel(0)];vis[f[0]]=1;while(f.length){const k=f.pop(),i=k%NG,j=(k-i)/NG;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const x=i+a,y=j+b,q=y*NG+x;if(x>=0&&y>=0&&x<NG&&y<NG&&!vis[q]&&!NB[q]){vis[q]=1;f.push(q)}}}
 for(let k=0;k<NB.length;k++)if(!vis[k])NB[k]=1}
function perto(i,j){if(!NB[j*NG+i])return[i,j];for(let r=1;r<14;r++){let m=null,md=1e9;for(let a=-r;a<=r;a++)for(let b=-r;b<=r;b++){if(max(abs(a),abs(b))!=r)continue;const x=i+a,y=j+b;if(x<0||y<0||x>=NG||y>=NG||NB[y*NG+x])continue;const d=a*a+b*b;if(d<md)md=d,m=[x,y]}if(m)return m}return[i,j]}
const gS=new Float32Array(NG*NG),pai=new Int32Array(NG*NG);
function rota(x0,z0,x1,z1){const[si,sj]=perto(cel(x0),cel(z0)),[ti,tj]=perto(cel(x1),cel(z1)),S0=sj*NG+si,T0=tj*NG+ti;gS.fill(1e9);gS[S0]=0;pai[S0]=-1;
 const hp=[[0,S0]],up=(e)=>{hp.push(e);let i=hp.length-1;while(i){const p=(i-1)>>1;if(hp[p][0]<=hp[i][0])break;[hp[p],hp[i]]=[hp[i],hp[p]];i=p}},pop=()=>{const r=hp[0],l=hp.pop();if(hp.length){hp[0]=l;let i=0;for(;;){let a=2*i+1,m=i;if(a<hp.length&&hp[a][0]<hp[m][0])m=a;if(a+1<hp.length&&hp[a+1][0]<hp[m][0])m=a+1;if(m==i)break;[hp[m],hp[i]]=[hp[i],hp[m]];i=m}}return r};
 const hh=(i,j)=>{const a=abs(i-ti),b=abs(j-tj);return max(a,b)+.414*min(a,b)};
 while(hp.length){const[f,k]=pop();if(k==T0)break;const i=k%NG,j=(k-i)/NG;if(f>gS[k]+hh(i,j)+.01)continue;
  for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){if(!a&&!b)continue;const x=i+a,y=j+b;if(x<0||y<0||x>=NG||y>=NG)continue;const q=y*NG+x;if(NB[q]||(a&&b&&(NB[j*NG+x]||NB[y*NG+i])))continue;
   const wx=cen(x),wz=cen(y),c=gS[k]+(a&&b?1.414:1)*(abs(wx)<6||abs(wz)<6?1.35:1);if(c<gS[q]){gS[q]=c;pai[q]=k;up([c+hh(x,y),q])}}}
 if(gS[T0]>1e8)return[];const o=[];let k=T0;while(k>=0){o.push([cen(k%NG),cen(floor(k/NG))]);k=pai[k]}return o.reverse()}
const comp=(x0,z0,x1,z1)=>{const r=rota(x0,z0,x1,z1);let d=0;for(let i=1;i<r.length;i++)d+=hypot(r[i][0]-r[i-1][0],r[i][1]-r[i-1][1]);return max(d,hypot(x1-x0,z1-z0))};
const reto=(x0,z0,x1,z1)=>{const d=hypot(x1-x0,z1-z0),n=Math.ceil(d/.7);for(let i=0;i<=n;i++){const t=i/n||0;if(NB[cel(lerp(z0,z1,t))*NG+cel(lerp(x0,x1,t))])return false}return true};
function sorteia(p,r){const[x,z,R]=P[p];for(let i=0;i<40;i++){const a=random()*7,d=Math.sqrt(random())*(r||R),u=x+cos(a)*d,v=z+sin(a)*d;if(!NB[cel(v)*NG+cel(u)])return[u,v]}const[i,j]=perto(cel(x),cel(z));return[cen(i),cen(j)]}

/* ===== ESTADO ===== */
const G0={ano:0,feitas:[],ctl:'erick',hora:7,dia:1,fim:0,beca:0,mis:null,foco:null,alb:0};
const CHAVE='anosdourados3d';let modo='titulo',sujo=0;
const eu=()=>chars[G0.ctl], disp=id=>(CFG[id].ano||0)<=G0.ano, tem=id=>G0.feitas.includes(id);
const estado=()=>({v:1,ano:G0.ano,feitas:G0.feitas,ctl:G0.ctl,hora:G0.hora,dia:G0.dia,fim:G0.fim,ch:AMIGOS.map(i=>{const c=chars[i];return[c.x,c.z,round(c.din),Object.keys(c.ac).filter(k=>c.ac[k]),c.tem||[]]})});
function salvar(){if(modo=='titulo')return;try{localStorage.setItem(CHAVE,JSON.stringify(estado()))}catch(e){}}
function carregar(s){if(!s||s.v!=1||!ANOS[s.ano])return false;Object.assign(G0,{ano:s.ano,feitas:s.feitas.filter(Number.isInteger),ctl:CFG[s.ctl]?s.ctl:'erick',hora:+s.hora||7,dia:+s.dia||1,fim:s.fim?1:0});
 AMIGOS.forEach((i,n)=>{const c=chars[i],d=s.ch?.[n];if(d){c.x=+d[0]||0;c.z=+d[1]||0;c.din=+d[2]||0;c.ac={};(d[3]||[]).forEach(k=>ITENS[k]&&(c.ac[k]=1));c.tem=(d[4]||[]).filter(k=>ITENS[k])}});return true}
let salvo=null;try{salvo=JSON.parse(localStorage.getItem(CHAVE))}catch(e){}

/* ===== SOM ===== */
let ac,som=true,mus;
const nota=(f,t=0,d=.15,v=.08,tp='triangle')=>{if(!ac||!som)return;const o=ac.createOscillator(),g=ac.createGain();o.type=tp;o.frequency.value=f;const T=ac.currentTime+t;g.gain.setValueAtTime(0,T);g.gain.linearRampToValueAtTime(v,T+.01);g.gain.exponentialRampToValueAtTime(.0004,T+d);o.connect(g).connect(ac.destination);o.start(T);o.stop(T+d+.05)};
const sfx={pega:()=>[660,880].forEach((f,i)=>nota(f,i*.07)),fala:()=>nota(280+random()*160,0,.07,.04),erro:()=>nota(160,0,.25,.07,'square'),ok:()=>[523,659,784,1047].forEach((f,i)=>nota(f,i*.1,.3)),ano:()=>[392,523,659,784,659,784,1047].forEach((f,i)=>nota(f,i*.15,.5,.1)),pulo:()=>nota(340,0,.12,.05,'sine'),chute:()=>nota(110,0,.12,.14,'sine')};
function musica(){let i=0;const ac1=[[262,330,392,494],[220,262,330,392],[175,220,262,330],[196,247,294,349]];clearInterval(mus);mus=setInterval(()=>{if(document.hidden)return;const c=ac1[floor(i/8)%4];if(i%8==0)nota(c[0]/2,0,1.7,.045,'sine');if(random()<.68)nota(c[floor(random()*4)]*(random()<.3?2:1),0,.7,.022);i++},300)}
function ligaSom(){if(!ac){try{ac=new(window.AudioContext||webkitAudioContext)();musica()}catch(e){}}ac?.resume?.()}

/* ===== INTERFACE ===== */
let tToast;const toast=(t,s=2.6)=>{const e=$('toast');e.textContent=t;e.classList.add('v');clearTimeout(tToast);tToast=setTimeout(()=>e.classList.remove('v'),s*1000)};
const feed=(id,t)=>{const p=document.createElement('p');p.style.setProperty('--k',CFG[id].cor);p.textContent=t;$('feed').append(p);while($('feed').children.length>4)$('feed').firstChild.remove();setTimeout(()=>p.remove(),9000)};
// No toque, o clique só chega quando o dedo sai da tela. Se nesse meio tempo abriu ou fechou alguma coisa embaixo dele, esse clique não vale
let mudou=0,encostou=0;const trocaTela=()=>mudou=performance.now();
addEventListener('pointerdown',()=>encostou=performance.now(),true);
addEventListener('click',e=>{if(e.detail&&encostou<mudou+150){e.stopPropagation();e.preventDefault()}},true);
let fila=[],aoFim=null;
function falar(ls,fim){fila=ls.slice();aoFim=fim;modo='dlg';trocaTela();proxFala()}
function proxFala(){if(!fila.length){$('dlg').hidden=true;modo='jogo';quemFala=ouvinte=null;const f=aoFim;aoFim=null;f&&f();return}
 const[a,...b]=fila.shift().split('|'),id=a=='eu'?G0.ctl:a,c=CFG[id],d=$('dlg');d.hidden=false;d.style.setProperty('--k',c.cor);d.children[1].textContent=c.nome;d.children[2].textContent=b.join('|');sfx.fala();
 const q=chars[id],f=d.children[0],antes=quemFala;quemFala=q?.on?q:null;f.style.backgroundImage='';f.textContent=q?.foto?'':c.nome.replace(/^(Dona|Seu|Tia|Vó|Mestre|Professora?|Carteiro) /,'')[0];if(q)pedeFoto(q,u=>{if(quemFala==q||!q.on){f.textContent='';f.style.backgroundImage=`url(${u})`}});
 if(q?.on){const e=eu(),tx=b.join('|');q.fala=clamp(tx.length*.055,1,3.6);q.humor=humorDe(tx);q.hm=q.fala+2.2;q.tf=random();
  if(q!=e)ouvinte=e;else if(antes&&antes!=e)ouvinte=antes;else{const m=G0.mis?.m||abertas().find(m=>m.who==G0.ctl),l=fila.map(x=>x.split('|')[0]).find(x=>x!='eu'&&x!=G0.ctl&&chars[x]?.on)||m?.giver;ouvinte=chars[l]?.on?chars[l]:null}if(ouvinte==q)ouvinte=null}}
$('dlg').onclick=()=>modo=='dlg'&&proxFala();
function painel(html,cls=''){modo='painel';trocaTela();$('painel').hidden=false;$('painel').innerHTML=`<div class="folha" ${cls}>${html}</div>`;}
function fechar(){$('painel').hidden=true;$('painel').innerHTML='';barra=null;aoTecla=null;modo='jogo';trocaTela()}
let aoTecla=null;
function opcoes(tit,txt,ops,sair='Agora não'){painel(`<h2>${esc(tit)}</h2><p>${esc(txt)}</p><div class="ops">${ops.map((o,i)=>`<button id="op${i}" ${i?'':'class="pri"'} ${o.off?'disabled':''}>${i+1}. ${esc(o.t)}</button>`).join('')}${sair?`<button id="opx">${esc(sair)}</button>`:''}</div>`);
 ops.forEach((o,i)=>$('op'+i).onclick=()=>{fechar();o.f()});if(sair)$('opx').onclick=fechar;aoTecla=k=>{const i=+k-1;if(ops[i]&&!ops[i].off){fechar();ops[i].f()}else if(k=='escape'&&sair)fechar()}}
let barra=null;
function ritmo(n,txt,fim){const larg=clamp(30-G0.ano,18,30);painel(`<h2>No ritmo!</h2><p>${esc(txt)}</p><div id="barra"><div id="zona"></div><div id="agulha"></div></div><div class="topo"><b id="hits"></b><button class="pri" id="bat">Agora!${TOUCH?'':' (Espaço)'}</button></div>`);
 barra={n,h:0,p:0,d:1,larg,ini:20+random()*50,fim,v:62+G0.ano*3};const at=()=>{$('zona').style.cssText=`left:${barra.ini}%;width:${larg}%`;$('hits').textContent=`${barra.h} de ${n} acertos`};at();
 const bate=()=>{if(!barra)return;if(barra.p>=barra.ini-1&&barra.p<=barra.ini+larg+1){barra.h++;nota(440+barra.h*70,0,.2);if(barra.h>=n){const f=barra.fim;fechar();f();return}barra.ini=random()*(100-larg);at()}else{sfx.erro();$('hits').textContent='Quase! Espere a agulha entrar no amarelo.'}};
 $('bat').onpointerdown=bate;$('bat').onclick=e=>{if(e.detail===0)bate()};barra.bate=bate;aoTecla=k=>{if(k==' '||k=='e'||k=='enter')bate()}}

function hudAno(){const n=conta();$('anoN').textContent=G0.fim?'Para sempre amigos':ANOS[G0.ano].n;$('pips').innerHTML=Array.from({length:10},(_,i)=>`<i class="${i<n?'ok':''}"></i>`).join('');$('cont').textContent=`Missões no ano: ${n}/10`}
const conta=()=>G0.feitas.filter(i=>floor(i/10)==G0.ano).length;
$('fr').innerHTML=AMIGOS.map((i,n)=>`<button id="f_${i}" style="--k:${CFG[i].cor}"><i><b>${n+1}</b></i><span>${CFG[i].nome}</span><small></small></button>`).join('');
AMIGOS.forEach(i=>$('f_'+i).onclick=e=>{trocar(i);e.currentTarget.blur()});
function hudAmigos(){AMIGOS.forEach(i=>{const b=$('f_'+i),c=chars[i],d=disp(i);b.className=i==G0.ctl?'on':(!d||(travado()&&!podeTrocar(i)))?'off':'';b.title=b.ariaLabel=CFG[i].nome+(d?'':' (ainda não entrou no grupo)');if(d&&c.md)pedeFoto(c,u=>b.children[0].style.backgroundImage=`url(${u})`);else b.children[0].style.backgroundImage='';
 b.children[2].textContent=!d?'Entra no '+ANOS[CFG[i].ano].n.split(' ')[0]+' ano':i==G0.ctl?'R$ '+round(c.din)+', você':`R$ ${round(c.din)}${c.act?', '+c.act:''}`})}

/* ===== TROCA DE PERSONAGEM ===== */
const atalho=i=>(TOUCH?'retrato ':'tecla ')+(AMIGOS.indexOf(i)+1);
const travado=()=>!!(G0.mis&&G0.mis.m.main), podeTrocar=i=>{const p=G0.mis?.m.passos[G0.mis.i];return !travado()||(p?.t=='swap'&&p.to==i)};
let voo=null;
function trocar(i){if(modo!='jogo'||i==G0.ctl)return;
 if(!disp(i)){sfx.erro();return toast(`${CFG[i].nome} só entra no grupo no ${ANOS[CFG[i].ano].n}.`)}
 if(!podeTrocar(i)){sfx.erro();return toast('Troca bloqueada durante a missão principal.')}
 const v=eu();v.path=null;v.esp=1;v.vel=0;G0.ctl=i;const c=eu();c.path=null;voo={t:0,p:cam.position.clone(),l:olho.clone()};hudAmigos();nota(520,0,.1);
 toast(`Você é o ${CFG[i].nome}. ${c.act?'Estava '+c.act+'.':''}`);
 const p=G0.mis?.m.passos[G0.mis.i];if(p?.t=='swap'&&p.to==i)avancar()}

/* ===== MISSÕES ===== */
const LISTA=[];ANOS.forEach((a,y)=>a.ms.forEach((m,i)=>{m.id=y*10+i;LISTA.push(m)}));
const abertas=()=>{if(G0.fim)return[];const r=ANOS[G0.ano].ms.filter(m=>!tem(m.id)),p=r.filter(m=>m.main),s=r.filter(m=>!m.main);return[...p.slice(0,1),...s.slice(0,3)]};
const foco=()=>{const a=abertas();return a.find(m=>m.id==G0.foco)||a[0]};
let coisas=[],bagagem=null,tempo=null;
const area=k=>{const c=chars[k];return P[k]||[c.x,c.z,4]};
function iniciar(m){if(m.main&&m.who!=G0.ctl){sfx.erro();toast(`Esta missão é do ${CFG[m.who].nome}. Troque para ele (${atalho(m.who)}).`,4);return}
 falar(m.intro,()=>{G0.mis={m,i:-1,n:0};toast(m.nome);avancar()})}
function limpa(){coisas.forEach(o=>{scene.remove(o.m);o.m.geometry.dispose()});coisas=[];tempo=null;if(bagagem){scene.remove(bagagem);bagagem=null}}
function avancar(){const M0=G0.mis;limpa();M0.i++;M0.n=0;const p=M0.m.passos[M0.i];hudAmigos();
 if(!p){if(!M0.m.main&&M0.m.passos.at(-1).t=='col'&&!M0.volta){M0.volta=1;return}return concluir()}
 const e=eu(),carga=k=>{bagagem=itemMesh(k);bagagem.scale.setScalar(.45+.3*clamp(e.h-1,0,.8));scene.add(bagagem)};
 if(p.carry)carga(p.carry);
 if(p.t=='col'){const usados=[];for(let i=0;i<p.n;i++){let q,t=0;do{q=sorteia(p.at)}while(t++<40&&usados.some(u=>hypot(u[0]-q[0],u[1]-q[1])<2.6));usados.push(q);const m=itemMesh(p.item);m.position.set(q[0],1,q[1]);if(p.item!='crianca')m.scale.setScalar(1.35);scene.add(m);coisas.push({m,x:q[0],z:q[1],r:random()*6})}
  if(p.time){const a=area(p.at);tempo=round(comp(e.x,e.z,a[0],a[1])/6+p.n*6+12);M0.lim=tempo}}
 if(p.t=='race'){let d=0,x=e.x,z=e.z;for(const k of p.route){const a=area(k);d+=comp(x,z,a[0],a[1]);x=a[0];z=a[1]}tempo=round(d/8.6*1.45+8);M0.lim=tempo;toast(TOUCH?'Valendo! Ligue o botão Correr.':'Valendo! Segure Shift para correr.')}
 if(p.t=='gol')bolaCentro()}
function cumpre(m){G0.feitas.push(m.id);const c=eu();c.din+=m.pago;G0.mis=null;G0.foco=null;hudAno();hudAmigos();salvar()}
function concluir(){const m=G0.mis.m;limpa();const fim=()=>{cumpre(m);sfx.ok();confete(eu().x,eu().z,40);festeja(1.7);toast(`Missão concluída: ${m.nome}. + R$ ${m.pago}`,3.4);if(conta()>=10)setTimeout(passarAno,1400)};m.fim.length?falar(m.fim,fim):fim()}
// quem estiver por perto comemora junto
function festeja(t){const e=eu();for(const i in chars){const c=chars[i];if(c.on&&!c.cfg.ad&&hypot(c.x-e.x,c.z-e.z)<11)c.alegre=t+random()*.4}}
function desistir(){if(!G0.mis)return;limpa();G0.mis=null;hudAmigos();toast('Missão deixada para depois.')}
function alvo(){const M0=G0.mis;if(!M0){const m=foco();if(!m)return null;if(m.main&&m.who!=G0.ctl){const c=chars[m.who];return{x:c.x,z:c.z,t:m.nome,d:`Troque para o ${CFG[m.who].nome} (${atalho(m.who)})`}}const c=chars[m.giver];return{x:c.x,z:c.z,t:m.nome,d:`Fale com ${CFG[m.giver].nome}`}}
 const p=M0.m.passos[M0.i],t=M0.m.nome;if(!p){const c=chars[M0.m.giver];return{x:c.x,z:c.z,t,d:`Volte até ${CFG[M0.m.giver].nome}`,fala:M0.m.giver}}
 if(p.t=='talk'||p.t=='quiz'){const c=chars[p.who];return{x:c.x,z:c.z,t,d:p.txt||'Responda à pergunta',fala:p.who}}
 if(p.t=='col'){let b=null,bd=1e9;const e=eu();for(const o of coisas){const d=hypot(o.x-e.x,o.z-e.z);if(d<bd)bd=d,b=o}return{x:b?.x||0,z:b?.z||0,t,d:`${p.txt} (${p.n-coisas.length}/${p.n})`}}
 if(p.t=='swap'){const c=chars[p.to];return{x:c.x,z:c.z,t,d:`${p.txt} (${atalho(p.to)})`}}
 if(p.t=='gol')return{x:bola.x,z:bola.z,t,d:`${p.txt} (${M0.n}/${p.n})`};
 const a=area(p.t=='race'?p.route[M0.n]:p.at);return{x:a[0],z:a[1],t,d:p.t=='race'?`${p.txt} (${M0.n+1}/${p.route.length})`:p.txt,anel:1}}
function passoMissao(dt){const M0=G0.mis;if(!M0||modo!='jogo')return;const p=M0.m.passos[M0.i],e=eu();if(!p)return;
 if(tempo!=null){tempo-=dt;if(tempo<=0){sfx.erro();toast('O tempo acabou. Respire e tente de novo!');M0.i--;avancar();return}}
 if(p.t=='go'){const a=area(p.at);if(hypot(e.x-a[0],e.z-a[1])<3.4){sfx.pega();avancar()}}
 else if(p.t=='race'){const a=area(p.route[M0.n]);if(hypot(e.x-a[0],e.z-a[1])<3.8){sfx.pega();if(++M0.n>=p.route.length)avancar()}}
 else if(p.t=='col'){for(const o of coisas)if(hypot(o.x-e.x,o.z-e.z)<1.5){scene.remove(o.m);o.m.geometry.dispose();gesto(e,o.m.viva?'acenar':'pegar',1.5);coisas.splice(coisas.indexOf(o),1);sfx.pega();if(!coisas.length)avancar();break}}
 else if(p.t=='gol'&&M0.n>=p.n)avancar()}
function passarAno(){if(modo!='jogo'&&modo!='painel'){return void setTimeout(passarAno,300)}if(modo=='painel')fechar();
 if(G0.ano>=ANOS.length-1)return finalFeliz();
 G0.ano++;G0.hora=7;G0.dia++;G0.foco=null;if(!disp(G0.ctl))G0.ctl='erick';entrarEmCena();refazer();hudAno();hudAmigos();salvar();sfx.ano();confete(eu().x,eu().z,160);telaAno()}
function entrarEmCena(){for(const i in CFG){const c=chars[i],d=disp(i);if(d&&!c.on){const p=CFG[i].dog?sorteia('coreto'):sorteia('patio');c.x=p[0];c.z=p[1]}c.on=c.g.visible=d}}
const refazer=()=>{for(const i in chars)vestir(chars[i])};
function telaAno(){const a=ANOS[G0.ano];modo='ano';trocaTela();$('ano').hidden=false;$('ano').innerHTML=`<div><div class="rostos">${AMIGOS.filter(disp).map(i=>`<i id="r_${i}" style="--k:${CFG[i].cor}"></i>`).join('')}</div><p>${G0.ano?'Mais um ano juntos! Agora vocês têm '+a.id+' anos.':'Era uma vez, no maternal...'}</p><h2>${a.n}</h2><p>${a.txt}</p><ul>${a.novo.map(x=>`<li>${TOUCH?x.replace('com a tecla','tocando no retrato'):x}</li>`).join('')}</ul><button id="segue">Vamos lá</button></div>`;AMIGOS.filter(disp).forEach(i=>pedeFoto(chars[i],u=>{const e=$('r_'+i);if(e)e.style.backgroundImage=`url(${u})`}));$('segue').onclick=()=>{$('ano').hidden=true;modo='jogo'};$('segue').focus()}

/* ===== FINAL FELIZ ===== */
let cena=null;
const capelos=[];
function jogaCapelos(){for(const i of[...AMIGOS,'bia','lara','julia','nina']){const c=chars[i],f=fundir(['capelo','capelo_pingente'],medidas('humano',1.78),{jaqueta:'#1c2b4a',acento:c.cfg.cor}),g=geometria(f,false);g.translate(0,-1.74,0);const m=new THREE.Mesh(g,MAT_ESTATUA);m.castShadow=true;scene.add(m);capelos.push({m,x:c.x,y:c.h+.1,z:c.z,a:(random()-.5)*1.1,b:2.6+random()*1.6,c:(random()-.5)*1.1,r:random()*4-2,s:random()*6-3})}G0.beca=2;refazer();sfx.ok();confete(cena.c[0],cena.c[1],120,2,9)}
function moverCapelos(dt){for(const k of capelos){if(k.y>.06||k.b>0){k.b-=5.2*dt;k.x+=k.a*dt;k.y+=k.b*dt;k.z+=k.c*dt;k.m.rotation.x+=k.r*dt*2;k.m.rotation.y+=k.s*dt;if(k.y<=.06){k.y=.06;k.b=0;k.m.rotation.x=round(k.m.rotation.x/PI)*PI*0}}k.m.position.set(k.x,k.y,k.z)}}
function finalFeliz(){G0.beca=1;G0.hora=17;refazer();limpa();modo='final';trocaTela();$('hud').hidden=$('toque').hidden=true;
 // ids, começo em x, z, distância entre eles e o que cada um faz
 const por=(ids,x0,z,dx,f)=>ids.forEach((i,n)=>{const c=chars[i];if(!c.on)return;c.x=x0+n*dx;c.z=z+(n%2)*.12;c.ang=0;c.path=null;c.vel=0;c.sempre=1;c.mkl=null;c.festa=f[n%f.length];c.ritmo=.9+random()*.25;c.mira=cam.position}),
  abraco=(x,z)=>{por(AMIGOS,x-1.11,z,.74,['abraco']);chars.erick.mkl=MASC.esq;chars.ezio.mkl=MASC.dir;AMIGOS.forEach(i=>chars[i].ritmo=1)};
 por(AMIGOS,-75.65,-90,1.1,['comemorar']);por(['bia','lara'],-77.9,-90.9,1.05,['comemorar','dancar']);por(['julia','nina'],-71.2,-90.9,1.05,['dancar','comemorar']);por(['helena','davi','raimundo','nair','cida','teo','jorge','marta'],-78.6,-93.6,1.32,['comemorar','falar','acenarL','dancar']);por(['caramelo'],-73.95,-88.7,1,[1]);
 const F0=['Formatura do Ensino Médio. A quadra onde saiu o primeiro gol nunca esteve tão cheia.','Erick encontrou o giz dourado no bolso. Victor riu. Silva cantou. Ezio desenhou os quatro, lado a lado.','Eles brigaram, mudaram, trabalharam, se apaixonaram. E, toda vez, voltaram uns para os outros.','Dez anos depois...','Erick dá aula na mesma quadra. Victor é engenheiro. Silva lota o coreto com a Giz Dourado. Ezio ilustrou um livro sobre quatro amigos.','Toda última sexta do mês, os quatro ainda se encontram no parque. A senha nunca mudou.','Anos Dourados. O que é dourado não apaga. Fim... feliz.'];
 Object.assign(bola,{x:-68,z:-86,a:0,c:0});cena={i:0,t:0,c:[-74,-90],r:6.4};$('fim').hidden=false;const mostra=()=>{$('fim').children[0].textContent=F0[cena.i];$('fim').children[1].textContent=cena.i<F0.length-1?'Continuar':'Seguir explorando o bairro';sfx.ano()};mostra();
 $('fim').children[1].onclick=()=>{cena.i++;if(cena.i==1){if(!capelos.length)jogaCapelos();abraco(-74,-90);cena.r=4.6}
  if(cena.i==3){flash();capelos.splice(0).forEach(k=>{scene.remove(k.m);k.m.geometry.dispose()});G0.fim=1;G0.beca=0;G0.hora=17.3;refazer();por(AMIGOS,34.2,42.6,1.2,['acenarL','comemorar']);por(['bia','lara'],32.2,41.7,1.0,['falar','dancar']);por(['julia','nina'],38.9,41.7,1.0,['dancar','falar']);por(['caramelo'],36,44,1,[1]);cena.c=[36,42];cena.r=6}
  if(cena.i==5){abraco(36,42.6);cena.r=4.7}
  if(cena.i>=F0.length){$('fim').hidden=true;cena=null;for(const i in chars)Object.assign(chars[i],{festa:0,sempre:0,mira:null,mkl:null,ritmo:1});$('hud').hidden=false;$('toque').hidden=!TOUCH;modo='jogo';yaw=0;hudAno();hudAmigos();salvar();toast('O bairro é de vocês. Troque de personagem e aproveite!',4);return}mostra()};$('fim').children[1].focus()}
const flash=()=>{$('flash').classList.add('v');requestAnimationFrame(()=>requestAnimationFrame(()=>$('flash').classList.remove('v')))};

/* ===== PARTÍCULAS ===== */
const NP=420,parts=[],pM=new THREE.InstancedMesh(new THREE.BoxGeometry(.16,.16,.03),new THREE.MeshBasicMaterial(),NP);pM.frustumCulled=false;pM.count=0;scene.add(pM);
const CC=['#ff5d47','#ffc933','#2a67c9','#23894a','#ff8fb3','#fff'];for(let i=0;i<NP;i++)pM.setColorAt(i,_c.set(CC[i%6]));
function confete(x,z,n,y=1.5,v=7){for(let i=0;i<n&&parts.length<NP;i++){const a=random()*7,s=random()*v*.6;parts.push({x,y,z,a:cos(a)*s,b:v*.5+random()*v*.8,c:sin(a)*s,t:2+random()*2,r:random()*6})}}
function moverParts(dt){for(let i=parts.length-1;i>=0;i--){const p=parts[i];p.t-=dt;p.b=max(p.b-9*dt,-2.2);p.x+=p.a*dt;p.y+=p.b*dt;p.z+=p.c*dt;p.r+=dt*5;if(p.t<0||p.y<0)parts.splice(i,1)}parts.forEach((p,i)=>{_m.compose(_v.set(p.x,p.y,p.z),_q.setFromEuler(_e.set(p.r,p.r*.7,0)),_s.set(1,1,1));pM.setMatrixAt(i,_m)});pM.count=parts.length;pM.instanceMatrix.needsUpdate=true}

/* ===== BOLA ===== */
const bola={x:-74,y:.24,z:-88,a:0,b:0,c:0,cool:0};{const l=new Lote();l.add('bola','#fff',0,0,0,.24,.24,.24);for(let i=0;i<8;i++){const a=i*2.4,b=i/4-.9;l.add('bola','#222',cos(a)*sqrt1(b)*.18,b*.18,sin(a)*sqrt1(b)*.18,.085,.085,.085)}bola.m=l.mesh();scene.add(bola.m)}
const bolaCentro=()=>Object.assign(bola,{x:-74,z:-88,y:.24,a:0,b:0,c:0,cool:1.2});
function moverBola(dt){const b=bola;b.cool-=dt;if(b.cool<=0)for(const i in chars){const c=chars[i];if(!c.on||c.cfg.ad||c.vel<.5)continue;const dx=b.x-c.x,dz=b.z-c.z,d=hypot(dx,dz);if(d<.85&&b.y<1.2){const f=c.vel*1.55+3;b.a=(sin(c.ang)*.75+dx/(d||1)*.35)*f;b.c=(cos(c.ang)*.75+dz/(d||1)*.35)*f;b.b=c.vel>6?3.4:1.4;b.cool=.25;gesto(c,'chutar',1.5,c.vel>5?MASC.pernas:null);if(i==G0.ctl)sfx.chute()}}
 b.b-=16*dt;b.x+=b.a*dt;b.y+=b.b*dt;b.z+=b.c*dt;if(b.y<.24){b.y=.24;b.b=abs(b.b)>1.2?-b.b*.55:0;const f=Math.exp(-1.1*dt);b.a*=f;b.c*=f}
 for(const s of[-1,1])if((b.x+74)*s>17.1&&abs(b.z+88)<2.95&&b.y<2.35){confete(b.x,b.z,50);sfx.ok();if(modo=='jogo'&&hypot(eu().x-b.x,eu().z-b.z)<40){toast('GOOOL!');festeja(2);if(G0.mis?.m.passos[G0.mis.i]?.t=='gol')G0.mis.n++}bolaCentro();break}
 if(abs(b.x+74)>17.5){b.x=-74+17.5*Math.sign(b.x+74);b.a*=-.65}if(abs(b.z+88)>11.5){b.z=-88+11.5*Math.sign(b.z+88);b.c*=-.65}
 b.m.position.set(b.x,b.y,b.z);b.m.rotation.x+=b.c*dt*3;b.m.rotation.z-=b.a*dt*3}

/* ===== CARROS ===== */
const carros=[['#e4583f',3,1,-60],['#ffc933',-3,-1,40],['#3f8fd0',3,1,50]].map(([c,z,d,x])=>{const l=new Lote();l.add('box',c,0,.7,0,4,.8,1.8);l.add('box',c,-.2,1.35,0,2.2,.7,1.6);l.add('box','#bfe3ee',-.2,1.35,0,2.25,.5,1.45);l.add('box','#bfe3ee',-.2,1.35,0,1.8,.5,1.64);for(const a of[-1.25,1.25])for(const b of[-.85,.85])l.add('disco','#222',a,.38,b,.38,.25,.38,PI/2);for(const b of[-.6,.6])l.add('box','#fff2c4',2,.75,b,.08,.2,.3);const m=l.mesh();if(d<0)m.rotation.y=PI;scene.add(m);return{m,x,z,d,v:8,b:{x0:0,x1:0,z0:z-.9,z1:z+.9,h:1.7,carro:1}}});
function moverCarros(dt){for(const c of carros){let para=false;for(const i in chars){const h=chars[i];const f=(h.x-c.x)*c.d;if(h.on&&abs(h.z-c.z)<2.6&&f>0&&f<10)para=true}for(const o of carros)if(o!=c&&o.z==c.z){const f=(o.x-c.x)*c.d;if(f>0&&f<9)para=true}c.v+=((para?0:8.5)-c.v)*min(1,dt*(para?6:1.2));c.esp=c.v<.6?(c.esp||0)+dt:0;c.b.h=c.esp>2.5?.1:1.7; /* parado há muito tempo: deixa passar */ c.x+=c.v*c.d*dt;if(c.x*c.d>175)c.x=-175*c.d;c.m.position.set(c.x,0,c.z);c.b.x0=c.x-2;c.b.x1=c.x+2}}

/* ===== ROTINA AUTÔNOMA ===== */
function plano(c){const h=G0.hora,i=c.id,a=G0.ano,am=AMIGOS.includes(i),q=AMIGOS.indexOf(i);
 if(c.cfg.dog)return h<8||h>20?['nair','dormindo']:h<13?['patio','esperando os amigos']:h<17?['coreto','brincando']:['lago','olhando os patos'];
 if(!am){const par=AMIGOS.find(k=>CFG[k].par==i);if(!par)return null;if(h>=7&&h<12)return['patio','na escola'];if(h<17||h>=21||h<7)return[h>=7&&h<17?'livraria':'vizinho','estudando'];return a>=11?[h<19?'lago':'coreto','com '+CFG[par].nome]:['coreto','com a turma']}
 const adulto=G0.fim;
 if(h<7||h>=21.5)return[c.cfg.casa,'descansando em casa'];
 if(h<12){if(adulto)return[['quadra','oficina','coreto','livraria'][q],['dando aula','trabalhando','ensaiando','desenhando'][q]];return h>=9.8&&h<10.4?['recreio','no recreio']:[h<9.8&&q%2==0?'sala':'patio','na escola']}
 if(h<13)return q%2?['lanchonete','almoçando']:[c.cfg.casa,'almoçando em casa'];
 if(h<17){if(a>=10&&!adulto)return[c.cfg.trab,'trabalhando'];return[['quadra','oficina','coreto','livraria'][q],['jogando bola','vendo os motores','cantarolando','desenhando'][q]]}
 if(h<19&&a>=11)return['lago','com a '+CFG[c.cfg.par].nome];
 if(h<19)return['parque','passeando no parque'];return['coreto','no ponto de encontro']}
const CONV=[['Trouxe figurinha repetida?','Quer brincar de pega-pega?','Meu desenho ficou torto, mas é bonito.'],['Bora para a quadra?','Você fez a lição?','O Caramelo comeu meu lanche. De novo.'],['A gente precisa ensaiar mais.','Senha do clube? Dourado.','Hoje o dia passou voando.'],['Turno puxado, mas valeu.','Sexta é dia do quarteto, não esquece.','Já pensou no que vai fazer depois da escola?']];
const fase=()=>G0.ano<4?0:G0.ano<7?1:G0.ano<10?2:3;
const EVT={'trabalhando':[14,'recebeu R$ 14 pelo turno'],'almoçando':[-6,'gastou R$ 6 no almoço'],'jogando bola':[3,'ganhou R$ 3 numa aposta de embaixadinhas'],'cantarolando':[4,'ganhou R$ 4 de gorjeta cantando'],'desenhando':[4,'vendeu um desenho por R$ 4'],'vendo os motores':[4,'ganhou R$ 4 ajudando na oficina'],'passeando no parque':[-3,'comprou pipoca por R$ 3'],'no recreio':[-2,'comprou um suco por R$ 2'],'dando aula':[30,'recebeu R$ 30 pela aula'],'ensaiando':[25,'recebeu R$ 25 pelo ensaio aberto']};
let horaEvt=7;
function eventos(){const h=floor(G0.hora);if(h==horaEvt)return;horaEvt=h;for(const i of AMIGOS){const c=chars[i];if(i==G0.ctl||!c.on)continue;let e=EVT[c.act];if(c.act.startsWith('com a '))e=[-8,`dividiu um sorvete ${c.act}`];if(e&&hypot(c.x-P[plano(c)[0]][0],c.z-P[plano(c)[0]][1])<24){c.din=max(0,c.din+e[0]);feed(i,CFG[i].nome+' '+e[1])}}hudAmigos();salvar()}
function andar(c,tx,tz,v,dt){const dx=tx-c.x,dz=tz-c.z,d=hypot(dx,dz);if(d<.15){c.vel=0;return true}const s=min(d,v*dt);c.x+=dx/d*s;c.z+=dz/d*s;c.vel=v;virar(c,atan2(dx,dz),dt*9);return d-s<.4}
function virar(c,a,k){let d=(a-c.ang)%(2*PI);if(d>PI)d-=2*PI;if(d<-PI)d+=2*PI;c.ang+=d*min(1,k)}
const olha=(c,o,dt)=>virar(c,atan2(o.x-c.x,o.z-c.z),dt*6);
// quem tem missão para você para e olha quando você chega perto, em vez de ir embora enquanto você procura o botão
const esperaVoce=(id,d)=>d<9&&abertas().some(m=>m.giver==id&&(!m.main||m.who==G0.ctl)&&(d<4.5||m==foco()));
function ia(c,dt){const e=eu(),d=hypot(c.x-e.x,c.z-e.z);c.vel=0;if(c.festa)return;
 if(modo=='dlg'&&quemFala&&d<7){const o=c==quemFala?ouvinte:quemFala;if(o&&o!=c)olha(c,o,dt);c.path=null;if(c.cfg.at){c.x=c.cfg.at[0];c.z=c.cfg.at[1]}return}
 vida(c,d,dt);
 if(c.cfg.at){c.x=c.cfg.at[0];c.z=c.cfg.at[1];if(d<9)olha(c,e,dt);else virar(c,sin(perf*.2+c.fase)*.7,dt);return}
 const M0=G0.mis,segue=M0&&M0.m.main&&M0.m.com.includes(c.id)&&M0.m.who==G0.ctl,al=alvoFala();
 if(M0?al==c.id&&d<9:modo!='titulo'&&esperaVoce(c.id,d)){olha(c,e,dt);c.path=null;return}
 if(d>5)c.pausa=5;if(!M0&&d<3&&modo!='titulo'&&(c.pausa=(c.pausa??5)-dt)>0){olha(c,e,dt);return}
 if(segue){c.act='na missão com você';const n=M0.m.com.indexOf(c.id);if(d<2.4+n*.9){c.path=null;return}
  if(d<26&&reto(c.x,c.z,e.x,e.z)){c.path=null;andar(c,e.x,e.z,d>6?8.8:4.6,dt);return}
  c.esp-=dt;if(!c.path||c.esp<0){c.path=rota(c.x,c.z,e.x,e.z);c.path.shift();c.esp=1.6}seguir(c,8.8,dt);return}
 const p=plano(c);if(!p)return;if(p[1]!=c.act||p[0]!=c.dest){c.act=p[1];c.dest=p[0];c.path=null;c.esp=random()*2;c.pi=0}
 if(c.path&&c.path.length){seguir(c,c.cfg.dog?4.4:c.longe?4.4:2.2,dt);return}
 if(c.par2&&!c.par2.path?.length)olha(c,c.par2,dt);c.esp-=dt;if(c.esp<0){c.par2=null;const a=P[p[0]],q=sorteia(p[0]);c.longe=hypot(c.x-a[0],c.z-a[1])>20;c.path=rota(c.x,c.z,q[0],q[1]);c.path.shift();c.esp=3+random()*7}
 else{const par=c.cfg.par&&chars[c.cfg.par];if(par?.on&&hypot(par.x-c.x,par.z-c.z)<6&&c.act.startsWith('com a ')){olha(c,par,dt);if(random()<dt*.5)coracao((c.x+par.x)/2,(c.z+par.z)/2)}}}
// gestos de quem está parado: acena quando você chega, treina embaixadinha, canta, conversa com o vizinho
const GESTOS={'jogando bola':['chutar'],'cantarolando':['falar'],'ensaiando':['falar','acenar'],'trabalhando':['pegar'],'vendo os motores':['pegar'],'no recreio':['comemorar','acenar'],'dando aula':['falar','acenar'],'com a turma':['falar','acenar'],'no ponto de encontro':['falar','acenar']};
function vida(c,d,dt){if(c.cfg.dog)return;if(d>15)c.novo=1;if(d<7&&c.novo&&modo=='jogo'&&!G0.mis){c.novo=0;if(AMIGOS.includes(c.id)||c.cfg.ad)gesto(c,'acenar')}
 c.vida-=dt;if(c.vida>0||c.path?.length)return;c.vida=4+random()*6;const g=GESTOS[c.act]||(c.act?.startsWith('com a ')?['falar']:0);c.par2=null;for(const i in chars){const o=chars[i];if(o!=c&&o.on&&!o.cfg.ad&&!o.cfg.dog&&hypot(o.x-c.x,o.z-c.z)<3.4&&!o.path?.length){c.par2=o;break}}if(g){const n=pick(g);if(n=='falar')c.fala=1.6+random()*1.6;else gesto(c,n)}else if(c.par2&&random()<.6)c.fala=1.5+random()}
function seguir(c,v,dt){const p=c.path;while(p.length>1&&hypot(p[1][0]-c.x,p[1][1]-c.z)<9&&reto(c.x,c.z,p[1][0],p[1][1]))p.shift();if(!p.length)return;if(andar(c,p[0][0],p[0][1],v,dt))p.shift()}
const cora=[];function coracao(x,z){const l=new Lote();for(const s of[-1,1])l.add('bola','#ff3f6c',.1*s,.08,0,.14,.14,.08);l.add('cone','#ff3f6c',0,-.1,0,.2,.32,.08,PI);const m=l.mesh(MAT,false);m.position.set(x,2.1,z);scene.add(m);cora.push({m,t:1.8})}

/* ===== CONTROLE ===== */
const tec={},jo={x:0,y:0};let yaw=0,pit=.32,zoom=6.4,correTq=false,puloPed=false,olho=new THREE.Vector3(),perf=0,turbo=0;
addEventListener('keydown',ev=>{const k=ev.key.toLowerCase();if(ev.ctrlKey||ev.metaKey||ev.altKey)return;
 if([' ','tab','arrowup','arrowdown','arrowleft','arrowright'].includes(k)&&modo!='titulo'&&modo!='ano'&&modo!='final')ev.preventDefault();
 if(ev.repeat)return;tec[k]=1;
 if(modo=='dlg'){if(k==' '||k=='e'||k=='enter'){ev.preventDefault();proxFala()}return}
 if(modo=='painel'){if(aoTecla){if(barra&&(k==' '||k=='enter'))ev.preventDefault();aoTecla(k)}return}
 if(modo!='jogo')return;
 if(k=='tab'){const l=AMIGOS.filter(disp);const n=l[(l.indexOf(G0.ctl)+(ev.shiftKey?l.length-1:1))%l.length];const p=G0.mis?.m.passos[G0.mis.i];trocar(p?.t=='swap'&&travado()?p.to:n)}
 if('1234'.includes(k))trocar(AMIGOS[+k-1]);if(k=='e'||k=='enter'){if(acao){tec.e=0;acao.f()}}if(k==' ')puloPed=true;if(k=='j')diario();if(k=='m')mapa()});
addEventListener('keyup',e=>{tec[e.key.toLowerCase()]=0});addEventListener('blur',()=>{for(const k in tec)tec[k]=0;salvar()});document.addEventListener('visibilitychange',()=>document.hidden&&salvar());
const cv=$('c');let arr=null;cv.addEventListener('pointerdown',e=>{arr={id:e.pointerId,x:e.clientX,y:e.clientY};try{cv.setPointerCapture(e.pointerId)}catch(_){}});
cv.addEventListener('pointermove',e=>{if(!arr||arr.id!=e.pointerId)return;const s=e.pointerType=='touch'?.007:.005;yaw-=(e.clientX-arr.x)*s;pit=clamp(pit+(e.clientY-arr.y)*s*.7,-.08,1.15);arr.x=e.clientX;arr.y=e.clientY});
for(const t of['pointerup','pointercancel'])cv.addEventListener(t,()=>arr=null);cv.addEventListener('wheel',e=>{e.preventDefault();zoom=clamp(zoom+e.deltaY*.006,3,13)},{passive:false});cv.addEventListener('contextmenu',e=>e.preventDefault());
{const j=$('joy'),b=j.firstElementChild;let id=null;const mv=e=>{if(e.pointerId!==id)return;const r=j.getBoundingClientRect();let x=(e.clientX-r.left-r.width/2)/(r.width/2),y=(e.clientY-r.top-r.height/2)/(r.height/2);const d=max(1,hypot(x,y));jo.x=x/d;jo.y=y/d;b.style.transform=`translate(${jo.x*38}px,${jo.y*38}px)`};
 j.onpointerdown=e=>{id=e.pointerId;j.setPointerCapture(id);mv(e)};j.onpointermove=mv;j.onpointerup=j.onpointercancel=()=>{id=null;jo.x=jo.y=0;b.style.transform=''};
 $('tC').onpointerdown=()=>{correTq=!correTq;$('tC').classList.toggle('on',correTq)};$('tP').onpointerdown=()=>puloPed=true;}
const agir=()=>{if(modo=='jogo'&&acao)acao.f()};if(TOUCH)$('tE').onpointerdown=$('acao').onpointerdown=agir;$('acao').onclick=e=>{if(!TOUCH||!e.detail)agir()};
function colide(c,ny){for(const b of[...caixas,...carros.map(k=>k.b)]){if(b.h<=ny+.55||c.x<b.x0-.36||c.x>b.x1+.36||c.z<b.z0-.36||c.z>b.z1+.36)continue;const px=clamp(c.x,b.x0,b.x1),pz=clamp(c.z,b.z0,b.z1);let dx=c.x-px,dz=c.z-pz,d=hypot(dx,dz);if(d>=.36)continue;
  if(d>1e-4){c.x=px+dx/d*.36;c.z=pz+dz/d*.36}else{const m=[c.x-b.x0,b.x1-c.x,c.z-b.z0,b.z1-c.z],i=m.indexOf(min(...m));if(i==0)c.x=b.x0-.36;else if(i==1)c.x=b.x1+.36;else if(i==2)c.z=b.z0-.36;else c.z=b.z1+.36}}
 if(noLago(c.x,c.z,.1)){const a=(c.x-72)/20.1,b=(c.z-72)/14.1,r=hypot(a,b)||1;c.x=72+a/r*20.12;c.z=72+b/r*14.12}c.x=clamp(c.x,-124,124);c.z=clamp(c.z,-124,124)}
function apoio(c){let h=0;for(const b of caixas)if(b.h<=c.y+.55&&b.h>h&&c.x>b.x0-.15&&c.x<b.x1+.15&&c.z>b.z0-.15&&c.z<b.z1+.15)h=b.h;return h}
function fisica(c,dt){const s=apoio(c);c.vy-=20*dt;c.y+=c.vy*dt;if(c.y<=s){c.y=c.chao?lerp(c.y,s,min(1,dt*18)):s;if(c.y<s-.02)c.y=max(c.y,s-.3);c.vy=0;c.chao=true}else if(c.y>s+.06){if(c.vy>=-1||c.y>s+.6)c.chao=false;else c.y=lerp(c.y,s,min(1,dt*14))}}
function jogador(dt){const c=eu();let mx=0,mz=0;if(modo=='jogo'){mx=(tec.d||tec.arrowright?1:0)-(tec.a||tec.arrowleft?1:0)+jo.x;mz=(tec.w||tec.arrowup?1:0)-(tec.s||tec.arrowdown?1:0)-jo.y;if(tec.q)yaw+=dt*2.1;if(tec.e&&!acao)yaw-=dt*2.1}
 const l=hypot(mx,mz),corre=tec.shift||correTq;let v=0;if(l>.12){v=(corre?8.8:4.9)*min(1,l)*(turbo>0?1.2:1);const a=yaw,fx=-sin(a),fz=-cos(a),dx=(fx*mz-fz*mx)/l,dz=(fz*mz+fx*mx)/l;const n=Math.ceil(v*dt/.25);for(let i=0;i<n;i++){c.x+=dx*v*dt/n;c.z+=dz*v*dt/n;colide(c,c.y)}virar(c,atan2(dx,dz),dt*12)}else{colide(c,c.y);if(modo=='dlg'){const o=c==quemFala?ouvinte:quemFala;if(o&&o!=c)olha(c,o,dt)}}
 c.vel+=(v-c.vel)*min(1,dt*12);if(puloPed&&c.chao&&modo=='jogo'){c.vy=7.4;c.y+=.08;c.chao=false;sfx.pulo()}puloPed=false;turbo-=dt}

/* ===== AÇÕES PERTO DO JOGADOR ===== */
let acao=null;const alvoFala=()=>G0.mis?alvo()?.fala:null;
function servicos(id){const c=eu(),o=[],pg=(v,f)=>()=>{if(c.din<v){sfx.erro();return toast('Falta dinheiro. Faça missões ou um turno de trabalho.')}c.din-=v;f();hudAmigos();salvar()};
 const lanche=(n,v)=>o.push({t:`${n}: R$ ${v} (corre mais rápido por 1 minuto)`,f:pg(v,()=>{turbo=60;sfx.pega();toast('Energia nova!')})});
 if(id=='cida')lanche('Pastel com caldo de cana',8);if(id=='rosa')lanche('Pipoca doce',5);
 if(id=='lia'&&G0.ano>=7)o.push({t:'Assistir a um filme: R$ 12 (passam 2 horas)',f:pg(12,()=>{flash();G0.hora=(G0.hora+2)%24;toast('Que filme! Você saiu do cinema sorrindo.')})});
 if(id=='dede'&&G0.ano>=5)o.push({t:'Ver acessórios',f:lojaRoupa});
 const loc={cida:'lanchonete',teo:'oficina',jorge:'mercado',marta:'livraria'}[id];if(G0.ano>=10&&loc&&CFG[G0.ctl].trab==loc&&!G0.mis)o.push({t:'Trabalhar um turno (R$ 25)',f:()=>ritmo(5,'Mantenha o ritmo do turno.',()=>{eu().din+=25;G0.hora=(G0.hora+1)%24;toast('Turno completo: + R$ 25');hudAmigos();salvar()})});return o}
function lojaRoupa(){const c=eu();c.tem=c.tem||[];opcoes('Loja do Dedé',`${CFG[G0.ctl].nome} tem R$ ${round(c.din)}.`,Object.entries(ITENS).map(([k,[n,v]])=>({t:c.tem.includes(k)?`${n}: ${c.ac[k]?'tirar':'usar'}`:`${n}: R$ ${v}`,off:!c.tem.includes(k)&&c.din<v,f:()=>{if(!c.tem.includes(k)){c.din-=v;c.tem.push(k);c.ac[k]=1}else c.ac[k]=!c.ac[k];vestir(c);sfx.pega();hudAmigos();salvar();lojaRoupa()}})),'Sair da loja')}
const PAPO={helena:'Quem pergunta aprende duas vezes.',davi:'Aqueceu antes de correr?',raimundo:'Conheço cada tijolo desta escola.',cida:'Sentou, comeu, sorriu.',jorge:'Promoção é comigo mesmo.',rosa:'Pipoca salgada ou doce?',marta:'Silêncio aqui, aventura nas páginas.',teo:'Se faz barulho, tem conserto.',nair:'Já comeu hoje, meu bem?',beto:'Carta boa chega cedo.',lia:'A próxima sessão está para começar.',iris:'Escuta só os passarinhos.',dede:'Isso aqui é a sua cara!',caramelo:'Au au! (abana o rabo)'};
function achaAcao(){if(modo!='jogo')return null;const e=eu(),M0=G0.mis,p=M0?.m.passos[M0.i],al=alvoFala();let b=null,bd=3;
 if(p&&(p.t=='bar'||p.t=='foto')){const a=area(p.at);if(hypot(e.x-a[0],e.z-a[1])<3.6)return p.t=='bar'?{t:'Começar',f:()=>ritmo(p.n,p.txt,avancar)}:{t:'Tirar a foto',f:()=>{flash();sfx.ok();G0.alb++;modo='espera';setTimeout(()=>{if(modo!='espera')return;modo='jogo';avancar()},400)}}}
 for(const i in chars){const c=chars[i];if(!c.on||i==G0.ctl)continue;let d=hypot(c.x-e.x,c.z-e.z);if(d>3)continue;if(i==al)d-=9;else if(!M0&&abertas().some(m=>m.giver==i&&(!m.main||m.who==G0.ctl)))d-=i==chars[foco()?.giver]?.id?6:3;if(d<bd)bd=d,b=c}if(!b)return null;const id=b.id,nm=CFG[id].nome;
 if(al==id)return{c:b,t:`Falar com ${nm}`,f:()=>{if(!p){concluir();return}if(p.t=='quiz'){const perg=()=>opcoes('Pergunta',p.q,p.o.map((t,i)=>({t,f:()=>{if(i==p.ok){sfx.ok();avancar()}else{sfx.erro();toast('Quase! Pense mais um pouco.');perg()}}})),null);perg()}else falar(p.l,avancar)}};
 const o=[];if(!M0)for(const m of abertas())if(m.giver==id)o.push({t:'Missão: '+m.nome,f:()=>iniciar(m)});const main=o.length;o.push(...servicos(id));
 const papo=()=>{const am=AMIGOS.includes(id);falar([`${id}|${am||CFG[id].ano==9?pick(CONV[fase()]):PAPO[id]||'Oi!'}`]);if(am&&CFG[id].par==null)return};
 return{c:b,t:main==1&&o.length==1?`${o[0].t}`:`Falar com ${nm}`,f:()=>o.length==0?papo():o.length==1&&main?o[0].f():opcoes(nm,PAPO[id]||'Oi!',o)}}

/* ===== DIÁRIO E MAPA ===== */
function diario(){if(modo!='jogo')return;const a=ANOS[G0.ano],ab=abertas(),M0=G0.mis,mem=LISTA.filter(m=>m.main&&tem(m.id));
 painel(`<div class="topo"><h2>Diário: ${a.n}</h2><button id="fx">Fechar</button></div><p>${M0?'Em andamento: '+M0.m.nome:'As missões de borda dourada são principais e bloqueiam a troca de personagem.'}</p>${M0?'<button id="des" style="background:#ffd9d1;margin-top:8px">Desistir desta missão</button>':''}<ul>${a.ms.map(m=>{const f=tem(m.id),o=ab.includes(m);return`<li class="${f?'feito':''} ${m.main?'main':''}"><div><b>${f||o||M0?.m==m?m.nome:'Ainda por descobrir'}</b><small>${f?'Concluída':o?(m.main?'Principal, com '+CFG[m.who].nome+'. ':'')+'Fale com '+CFG[m.giver].nome:'Abre ao concluir as anteriores'}</small></div>${o&&!M0?`<button data-m="${m.id}">Guiar</button>`:''}</li>`}).join('')}</ul><h3>Memórias do quarteto: ${mem.length} de 52</h3><p>${mem.length?mem.slice(-8).map(m=>m.nome).join(', '):'Cada missão principal vira uma lembrança.'}</p>`,'id="dia"');
 $('fx').onclick=fechar;if(M0)$('des').onclick=()=>{fechar();desistir()};$('painel').querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{G0.foco=+b.dataset.m;fechar()});aoTecla=k=>(k=='j'||k=='escape')&&fechar()}
const ROT={lanchonete:'Lanches',sorveteria:'Sorvetes',loja:'Loja',oficina:'Oficina',mercado:'Mercado',livraria:'Livraria',coreto:'Coreto',lago:'Lago',vizinho:'Vizinho'};
const mapaBase=document.createElement('canvas');
function fazMapa(){mapaBase.width=mapaBase.height=1024;const g=mapaBase.getContext('2d'),k=1024/W;g.drawImage(chao,0,0,1024,1024);g.translate(512,512);g.scale(k,k);for(const b of caixas)if(b.h>3){const w=b.x1-b.x0,d=b.z1-b.z0;if(w>5&&d>5){g.fillStyle='#8f3426';g.fillRect(b.x0,b.z0,w,d);g.fillStyle='#c9683d';g.fillRect(b.x0+.6,b.z0+.6,w-1.2,d-1.2)}else if(abs(w-.6)<.01&&abs(d-.6)<.01&&b.h==4){g.fillStyle='#3f8a45';g.beginPath();g.arc((b.x0+b.x1)/2,(b.z0+b.z1)/2,1.7,0,7);g.fill()}}}
function pinos(g,k,tam){const pt=(x,z,c,r)=>{g.fillStyle=c;g.strokeStyle='#fff';g.lineWidth=tam*.25;g.beginPath();g.arc(x*k,z*k,r,0,7);g.fill();g.stroke()};if(!G0.mis)for(const m of abertas()){const c=chars[m.giver];pt(c.x,c.z,m.main?'#ffc933':'#7cc9ff',tam*.8)}
 for(const i of AMIGOS)if(chars[i].on&&i!=G0.ctl)pt(chars[i].x,chars[i].z,CFG[i].cor,tam*.75);const a=alvo();if(a)pt(a.x,a.z,'#ff2f1a',tam)
 const e=eu();g.save();g.translate(e.x*k,e.z*k);g.rotate(PI-e.ang);g.fillStyle=CFG[G0.ctl].cor;g.strokeStyle='#fff';g.lineWidth=tam*.35;g.beginPath();g.moveTo(0,-tam*1.7);g.lineTo(tam*1.1,tam*1.2);g.lineTo(0,tam*.6);g.lineTo(-tam*1.1,tam*1.2);g.closePath();g.fill();g.stroke();g.restore()}
function mapa(){if(modo!='jogo')return;painel('<div class="topo" style="margin-bottom:12px"><h2>Mapa do bairro</h2><button id="fx">Fechar</button></div><canvas id="mp" width="1100" height="1100"></canvas><p style="margin-top:8px">Vermelho: seu destino. Dourado e azul: missões. Outras cores: amigos.</p>','id="mapa" style="width:min(720px,100%,calc(100vh - 150px + 48px))"');
 const g=$('mp').getContext('2d'),k=1100/256;g.drawImage(mapaBase,(12/W)*1024,(12/W)*1024,256/W*1024,256/W*1024,0,0,1100,1100);g.translate(550,550);g.font='800 24px "Baloo 2",sans-serif';g.textAlign='center';g.lineJoin='round';
 for(const n in P){if(['casas','parque','sala','portao','recreio'].includes(n))continue;const casa=P[n][1]>45&&P[n][0]<-20,y=P[n][1]*k+(casa?(P[n][1]<60?-6:14):0),t=ROT[n]||NOMES[n].replace(/^Casa d[oa] /,'');g.strokeStyle='#fff7e2';g.lineWidth=7;g.strokeText(t,P[n][0]*k,y);g.fillStyle='#1c2b28';g.fillText(t,P[n][0]*k,y)}
 pinos(g,k,11);$('fx').onclick=fechar;aoTecla=k=>(k=='m'||k=='escape')&&fechar()}
const mg=$('mini').getContext('2d');function mini(){const e=eu(),R=52,k=328/(R*2);mg.setTransform(1,0,0,1,0,0);mg.save();mg.beginPath();mg.arc(164,164,164,0,7);mg.clip();mg.fillStyle='#74b34a';mg.fillRect(0,0,328,328);const s=1024/W;mg.drawImage(mapaBase,(e.x-R+140)*s,(e.z-R+140)*s,R*2*s,R*2*s,0,0,328,328);mg.translate(164-e.x*k,164-e.z*k);
 const a=alvo();pinos(mg,k,8);if(a){const dx=a.x-e.x,dz=a.z-e.z,d=hypot(dx,dz);if(d>R-5){mg.fillStyle='#ff2f1a';mg.strokeStyle='#fff';mg.lineWidth=3;mg.beginPath();mg.arc((e.x+dx/d*(R-5))*k,(e.z+dz/d*(R-5))*k,10,0,7);mg.fill();mg.stroke()}}mg.restore()}
$('mini').onclick=mapa;$('bDia').onclick=diario;$('bMapa').onclick=mapa;$('bSom').onclick=()=>{som=!som;$('bSom').textContent=som?'Som':'Mudo'};

/* marcadores */
const farol=new THREE.Mesh(new THREE.CylinderGeometry(.9,.9,26,20,1,true),new THREE.MeshBasicMaterial({color:'#ffc933',transparent:true,opacity:.28,side:THREE.DoubleSide,depthWrite:false,fog:false}));scene.add(farol);
const anel=new THREE.Mesh(new THREE.TorusGeometry(2.6,.12,6,36),new THREE.MeshBasicMaterial({color:'#ffc933'}));anel.rotation.x=PI/2;scene.add(anel);
const marca=['#ffc933','#4cb4ff','#4cb4ff','#4cb4ff'].map(c=>{const l=new Lote();l.add('cone',c,0,.35,0,.17,.7,.17,PI);l.add('bola',c,0,-.18,0,.13,.13,.13);const m=l.mesh(new THREE.MeshBasicMaterial({vertexColors:true}),false);m.visible=false;scene.add(m);return m});

/* ===== DIA E NOITE ===== */
const CEUS=[[0,'#0d1a45','#2c3f73','#9db8ff',.75,1.15],[5,'#16265a','#55568c','#9db8ff',.7,1.15],[6.2,'#5a86c4','#ffb58a','#ffb070',1.4,1.4],[8,'#3f9be0','#cdeaf2','#fff0d0',2.6,1.75],[13,'#2f8fe0','#c8e9f5','#fffaf0',2.9,1.85],[16,'#4794d8','#ffe6b8','#ffdf9e',2.7,1.7],[17.8,'#5b6fbd','#ff9a5a','#ff9a4d',2.1,1.45],[19,'#2c2f70','#d2607a','#b98ad0',.8,1.15],[20.2,'#0f1c4c','#33447c','#9db8ff',.75,1.15],[24,'#0d1a45','#2c3f73','#9db8ff',.75,1.15]];
const cA=new THREE.Color(),cB=new THREE.Color();
function tempoDia(dt){const h=G0.hora;let i=0;while(CEUS[i+1][0]<h)i++;const a=CEUS[i],b=CEUS[i+1],t=(h-a[0])/(b[0]-a[0]),mix=n=>cA.set(a[n]).lerp(cB.set(b[n]),t);
 ceuU.topo.value.copy(mix(1));ceuU.base.value.copy(mix(2));scene.fog.color.copy(ceuU.base.value);sol.color.copy(mix(3));sol.intensity=lerp(a[4],b[4],t);hemi.intensity=lerp(a[5],b[5],t);hemi.color.copy(ceuU.topo.value).lerp(cB.set('#fff'),.6);
 const dia=h>5.6&&h<19.2,an=dia?(h-5.6)/13.6*PI:PI*.35;const y=max(sin(an),.17),dir=_v.set(cos(an)*.95,y,.45).normalize();ceuU.sd.value.copy(dir);ceuU.sc.value.copy(sol.color).multiplyScalar(dia?1:.55);
 const e=cena?{x:cena.c[0],z:cena.c[1]}:eu(),q=2;const cx=round(e.x/q)*q,cz=round(e.z/q)*q;sol.target.position.set(cx,0,cz);sol.position.set(cx+dir.x*120,dir.y*120,cz+dir.z*120);
 const noite=clamp(h<12?(6.6-h)/.9:(h-17.8)/1.2,0,1);VIDRO.emissiveIntensity=noite*.95;estrelas.material.opacity=noite;matNuvem.emissiveIntensity=.35-noite*.25;
 let bp=null,bd=900;for(const p of postes){const d=(p[0]-e.x)**2+(p[1]-e.z)**2;if(d<bd)bd=d,bp=p}if(bp)poste.position.set(bp[0],4.2,bp[1]);poste.intensity=noite*(bp?60*clamp(1.6-bd/500,0,1):0);
 nuvens.forEach((n,j)=>{n.position.x+=dt*(1+j*.12);if(n.position.x>280)n.position.x=-280})}

/* ===== CÂMERA ===== */
const naSala=c=>c.x>-46&&c.x<-30&&c.z>-56&&c.z<-42;
const goalP=new THREE.Vector3(),goalL=new THREE.Vector3();let lado=0;
const tapa=(x,y,z)=>y<.35||caixas.some(b=>b.h>2.6&&b.x1-b.x0+b.z1-b.z0>2&&y<b.h+.3&&x>b.x0-.3&&x<b.x1+.3&&z>b.z0-.3&&z<b.z1+.3);
const abreLente=(f,dt)=>{const base=cam.aspect<1?68:58,q=f||base;campo+=((q-(campo||base))*(1-Math.exp(-dt*5)));if(!campo)campo=base;if(abs(cam.fov-campo)>.02){cam.fov=campo;cam.updateProjectionMatrix()}};
function camera(dt){
 if(modo=='titulo'){const p=cam.aspect<1,a=sin(perf*.16)*.16,D=p?6.6:5.4,cx=CAPA[0]-(p?0:1.45),l=1.32+(p?-.12:0);campo=0;cam.fov=p?52:42;cam.updateProjectionMatrix();cam.position.set(cx+sin(a)*D,1.52+sin(perf*.23)*.10,CAPA[1]+cos(a)*D);cam.lookAt(cx,l,CAPA[1]-1);return}
 if(cena){cena.t+=dt;cena.q=lerp(cena.q??cena.r,cena.r,1-Math.exp(-dt*1.5));const a=sin(cena.t*.22)*.42,r=cena.q*(cam.aspect<1?1.45:1)+sin(cena.t*.15)*.5;abreLente(cam.aspect<1?60:46,dt);cam.position.set(cena.c[0]+sin(a)*r,1.95,cena.c[1]+cos(a)*r);cam.lookAt(cena.c[0],.78,cena.c[1]);if(cena.i==0&&cena.t>3&&!capelos.length)jogaCapelos();moverCapelos(dt);if(random()<dt*1.6)confete(cena.c[0]+(random()-.5)*16,cena.c[1]-6+(random()-.5)*8,45,6+random()*5,9);return}
 const c=eu(),sala=naSala(c);telhadoSala.visible=!sala;const p=sala?max(pit,.85):pit;let D=(sala?min(zoom,6):zoom)*lerp(.72,1,clamp((c.h-1)/.75,0,1));goalL.set(c.x,c.y+c.h*.86,c.z);
 let dx=sin(yaw)*cos(p),dy=sin(p),dz=cos(yaw)*cos(p),conversa=false;
 // conversa: a câmera chega perto e mostra o rosto de quem fala
 if(modo=='dlg'&&quemFala){const A=quemFala,B=ouvinte&&hypot(ouvinte.x-A.x,ouvinte.z-A.z)<7?ouvinte:null;if(hypot(A.x-c.x,A.z-c.z)<9){conversa=true;let ux=sin(A.ang),uz=cos(A.ang),sep=1.4;if(B){ux=B.x-A.x;uz=B.z-A.z;sep=hypot(ux,uz)||1;ux/=sep;uz/=sep}
   const ya=A.y+A.md.olhos,yb=B?B.y+B.md.olhos:ya;if(!lado)lado=(cam.position.x-A.x)*uz-(cam.position.z-A.z)*ux>0?1:-1;const R=((cam.aspect<1?2.5:2.15)+sep*.42)*clamp((ya+yb)/3,.66,1),m=B?sep*(cam.aspect<1?.13:.26):0;goalL.set(A.x+ux*m,lerp(ya,yb,.3)-(cam.aspect<1?.24:.18)*R*.5,A.z+uz*m);
   const an=B?.80:.35,vx=ux*sin(an)+uz*lado*cos(an),vz=uz*sin(an)-ux*lado*cos(an);dx=vx;dz=vz;dy=.13;D=R*1.22;const n=hypot(dx,dy,dz);dx/=n;dy/=n;dz/=n;if(sala||[.4,.7,1].some(k=>tapa(goalL.x+dx*D*k,goalL.y+dy*D*k,goalL.z+dz*D*k))){const x2=ux*sin(an)-uz*lado*cos(an),z2=uz*sin(an)+ux*lado*cos(an);if(![.4,.7,1].some(k=>tapa(goalL.x+x2*D*k,goalL.y+dy*D*k,goalL.z+z2*D*k))){dx=x2;dz=z2}}}}
 if(!conversa)lado=0;abreLente(conversa?(cam.aspect<1?50:40):0,dt);
 for(let i=1;i<=12;i++){const d=D*i/12;if(tapa(goalL.x+dx*d,goalL.y+dy*d,goalL.z+dz*d)){D=max(1.1,D*(i-1)/12);break}}
 goalP.set(goalL.x+dx*D,goalL.y+dy*D,goalL.z+dz*D);
 if(voo){voo.t+=dt/1.5;const t=min(1,voo.t),s=t*t*(3-2*t),dd=voo.p.distanceTo(goalP);cam.position.lerpVectors(voo.p,goalP,s);cam.position.y+=sin(t*PI)*min(26,dd*.35);olho.lerpVectors(voo.l,goalL,s);if(t>=1)voo=null}
 else{const v=conversa?4.5:11;cam.position.lerp(goalP,1-Math.exp(-dt*v));olho.lerp(goalL,1-Math.exp(-dt*(conversa?6:16)))}
 cam.lookAt(olho)}

/* ===== CAPA: o quarteto e o Caramelo posando em frente à escola ===== */
const CAPA=[-73,-25.6];let atores=[];
function montarCapa(){const faz=(id,x,z,o)=>{const c={id,cfg:CFG[id],g:new THREE.Group(),x:CAPA[0]+x,z:CAPA[1]+z,y:0,vy:0,ang:0,vel:0,fase:random()*9,ac:{},act:'',on:true,chao:true,malhas:{},ano:11,sempre:1,...o};scene.add(c.g);vestir(c);atores.push(c)};
 faz('erick',-1.08,0,{festa:'abraco',mkl:MASC.esq,braco:'acenar'});faz('victor',-.36,.06,{festa:'abraco'});faz('silva',.38,0,{festa:'abraco'});faz('ezio',1.10,.05,{festa:'abraco',mkl:MASC.dir});faz('caramelo',.02,.98,{senta:1});atores.forEach((c,i)=>c.mira=cam.position)}
function desmontarCapa(){for(const c of atores){despir(c);scene.remove(c.g);c.esq.dispose()}atores=[]}

/* ===== LAÇO PRINCIPAL ===== */
let tHud=0,tSave=0;
function tick(dt){perf+=dt;
 if(modo=='jogo'||modo=='titulo'){G0.hora+=dt/26;if(G0.hora>=24){G0.hora-=24;G0.dia++}}
 if(modo!='titulo'&&modo!='final'&&modo!='ano'){jogador(dt);eventos()}else if(modo=='titulo'){}
 obra=0;const capa=modo=='titulo';for(const c of atores)animar(c,dt);
 for(const i in chars){const c=chars[i];if(!c.on)continue;if(capa&&!c.cfg.ad){c.g.visible=false;continue}if(i!=G0.ctl||capa)ia(c,dt);if(!cena&&!c.cfg.at)fisica(c,dt);else c.y=cena&&hypot(c.x-36,c.z-36)<4.6?.4:0;animar(c,dt)}
 moverBola(dt);moverCarros(dt);moverParts(dt);passoMissao(dt);
 if(barra){barra.p+=barra.d*barra.v*dt;if(barra.p>100){barra.p=100;barra.d=-1}if(barra.p<0){barra.p=0;barra.d=1}$('agulha').style.left=barra.p+'%'}
 coisas.forEach(o=>{if(o.m.viva){const e=eu();o.m.position.y=abs(sin(perf*4+o.r))*.10;o.m.rotation.y=atan2(e.x-o.x,e.z-o.z)}else{o.m.position.y=1+sin(perf*3+o.r)*.13;o.m.rotation.y=perf*1.6+o.r}});
 for(let i=cora.length-1;i>=0;i--){const o=cora[i];o.t-=dt;o.m.position.y+=dt*.7;o.m.rotation.y+=dt*2;if(o.t<0){scene.remove(o.m);o.m.geometry.dispose();cora.splice(i,1)}}
 patos.forEach((p,i)=>{const a=perf*.09*(i%2?1:-1)+i*1.3,rx=9+i*1.4,rz=5+i*1.1;p.position.set(77+cos(a)*rx*.8,.08+sin(perf*2+i)*.03,72+sin(a)*rz);p.rotation.y=atan2(-sin(a)*rx*.8,cos(a)*rz)+(i%2?0:PI)});
 agua.material.color.set('#3fa3c8').offsetHSL(sin(perf)*.006,0,sin(perf*1.7)*.012);
 if(bagagem){const e=eu(),a=e.ossos[iH('mao.L')],b=e.ossos[iH('mao.R')];e.g.updateMatrixWorld(true);_v.setFromMatrixPosition(a.matrixWorld);const x=_v.x,y=_v.y,z=_v.z;_v.setFromMatrixPosition(b.matrixWorld);bagagem.position.set((x+_v.x)/2+sin(e.ang)*.10,(y+_v.y)/2+.09,(z+_v.z)/2+cos(e.ang)*.10);bagagem.rotation.y=e.ang}
 // marcadores e HUD
 const jog=modo!='titulo'&&modo!='final',a=jog?alvo():null;const papo=modo=='dlg';if(papo!=emPapo){emPapo=papo;document.body.classList.toggle('papo',papo)}farol.visible=!!a&&!papo;anel.visible=!!(a&&a.anel&&!papo);
 if(a){farol.position.set(a.x,13,a.z);const e=eu(),d=hypot(a.x-e.x,a.z-e.z);farol.material.opacity=clamp(d/60,.07,.3);anel.position.set(a.x,.35+sin(perf*3)*.15,a.z);anel.scale.setScalar(1+sin(perf*3)*.05)}
 const ab=jog&&!papo&&!G0.mis?abertas():[];marca.forEach(m=>m.visible=false);ab.forEach(m=>{const s=marca[m.main?0:1+ab.filter(q=>!q.main).indexOf(m)],c=chars[m.giver];s.visible=true;s.position.set(c.x+(ab.some(o=>o!=m&&o.giver==m.giver&&o.main)?.5:0),c.y+(c.h||1)+.75+sin(perf*4)*.1,c.z);s.rotation.y=perf*2});
 acao=jog?achaAcao():null;
 tHud-=dt;if(tHud<0&&jog){tHud=.09;const b=$('acao');b.hidden=!acao;if(acao)b.textContent=(TOUCH?'':'E: ')+acao.t;$('crono').hidden=tempo==null;if(tempo!=null)$('crono').textContent=Math.ceil(tempo)+' s';
  const h=floor(G0.hora);$('rel').textContent=`${h}h${String(floor((G0.hora%1)*6)*10).padStart(2,'0')}, ${h<6?'madrugada':h<12?'manhã':h<18?'tarde':'noite'}`;$('din').textContent='R$ '+round(eu().din);
  $('obj').hidden=!a&&!G0.fim;$('guia').hidden=!a;if(a){const e=eu(),d=hypot(a.x-e.x,a.z-e.z);$('objT').textContent=a.t;$('objD').textContent=a.d;$('dist').textContent=round(d)+' m';const an=atan2(a.x-e.x,a.z-e.z)-(yaw+PI);$('seta').setAttribute('transform',`rotate(${-an*180/PI} 12 12)`)}else if(G0.fim){$('objT').textContent='Final feliz alcançado';$('objD').textContent='Explore livremente com qualquer um dos quatro.'}
  mini()}
 tSave+=dt;if(tSave>12&&jog){tSave=0;hudAmigos();salvar()}
 tempoDia(dt);camera(dt);ceu.position.copy(cam.position);estrelas.position.copy(cam.position)}
let ult=0,lento=0,media=16;
function quadro(t){requestAnimationFrame(quadro);const ms=t-ult;ult=t;const dt=clamp(ms/1000,.001,.05);
 // aparelho lento: menos resolução e menos bonecos detalhados. Antes de desenhar, porque mudar o tamanho apaga a tela
 if(ms<400){media=lerp(media,ms,.03);if(media>30&&t-lento>3500&&pr>.8){lento=t;media=20;if(renderer.shadowMap.type==THREE.PCFSoftShadowMap&&pr<=1.01){renderer.shadowMap.type=THREE.PCFShadowMap;sol.shadow.mapSize.set(1024,1024);sol.shadow.map?.dispose();sol.shadow.map=null}pr=max(.8,pr-.25);alcance=max(5,alcance-2.5);renderer.setPixelRatio(pr);resize()}}
 tick(dt);if(filaFotos.length)revelarFotos();renderer.render(scene,cam)}

function comecar(novo){ligaSom();desmontarCapa();$('titulo').hidden=true;$('hud').hidden=false;$('toque').hidden=!TOUCH;modo='jogo';entrarEmCena();refazer();hudAno();hudAmigos();const c=eu();yaw=novo?PI:c.ang+PI;goalL.set(c.x,1.4,c.z);voo={t:.1,p:cam.position.clone(),l:new THREE.Vector3(CAPA[0],1.4,CAPA[1])};horaEvt=floor(G0.hora);
 if(novo){G0.hora=7;telaAno()}else if(conta()>=10&&!G0.fim)passarAno();salvar()}
async function montar(quente){
 document.body.classList.toggle('touch',TOUCH);if(TOUCH){$('bDia').textContent='Diário';$('bMapa').textContent='Mapa';$('dlg').lastElementChild.textContent='Toque para continuar'}if(TOUCH)$('teclas').textContent='Use o controle à esquerda para andar, arraste a tela para girar a câmera e toque nos botões à direita.';
 try{await Promise.race([document.fonts.load('800 40px "Baloo 2"'),new Promise(r=>setTimeout(r,1500))])}catch(e){}
 cenario();for(const k in lotes)scene.add(lotes[k].mesh());const v=vidro.mesh(VIDRO,false);scene.add(v);navegar();fazMapa();
 const ini={erick:[-60,-22],victor:[-57,-24]};for(const i in CFG){const p=CFG[i].at||ini[i]||[-60,-28];criar(i,CFG[i],p[0],p[1])}
 for(const i of AMIGOS)chars[i].tem=[];if(!carregar(salvo))salvo=null;if(quente)carregar(quente);G0.hora=salvo||quente?G0.hora:16.4;entrarEmCena();refazer();montarCapa();
 const j=$('jogar');j.disabled=false;j.textContent=salvo?`Continuar: ${ANOS[G0.ano].n}`:'Começar a história';j.onclick=()=>comecar(!salvo);
 if(salvo){$('novo').hidden=false;let ok=0;$('novo').onclick=()=>{if(!ok){ok=1;$('novo').textContent='Apagar progresso e recomeçar?';return}Object.assign(G0,{ano:0,feitas:[],ctl:'erick',hora:7,dia:1,fim:0});for(const i of AMIGOS){const c=chars[i];c.din=20;c.ac={};c.tem=[];c.on=false}chars.erick.x=-60;chars.erick.z=-22;chars.victor.x=-57;chars.victor.z=-24;chars.erick.on=chars.victor.on=true;comecar(true)}}
 requestAnimationFrame(quadro);if(quente)comecar(false)}
window.jogo={G0,chars,LISTA,tick,alvo,trocar,P,get modo(){return modo},get acao(){return acao},get coisas(){return coisas},get barra(){return barra},bola,rota,desistir,render:()=>{if(filaFotos.length)revelarFotos();renderer.render(scene,cam)},cam,quem:()=>[quemFala?.id,ouvinte?.id],zoom:z=>{zoom=z},atores,refazer,entrarEmCena,avancar,falar,proxFala,anima:dt=>{perf+=dt;for(const i in chars)animar(chars[i],dt)},dia:()=>tempoDia(0),semCapa:desmontarCapa,fundir,vestir,info:renderer.info,vista:(y,p)=>{yaw=y;pit=p},NB,area,cel,sorteia};
window.claude?.hot?.snapshot?.(()=>modo=='titulo'?null:estado());
const boot=d=>montar(d&&d.v==1?d:null);window.claude?.hot?.ready?window.claude.hot.ready(boot):boot(window.claude?.hot?.data);
