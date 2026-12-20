// Live Spine stages: <div class="stage" data-rig="nocturne" data-view="800,1000,20" data-ctl="bones,speed,bg">
{
const still=matchMedia('(prefers-reduced-motion:reduce)').matches, S=[];
const mk=(t,on,f)=>{const b=document.createElement('button');b.type='button';b.className='pill';b.textContent=t;if(on!==undefined)b.setAttribute('aria-pressed',on);b.onclick=()=>f(b);return b};
document.querySelectorAll('.stage[data-rig]').forEach(el=>{
  const name=el.dataset.rig,[vw,vh,y0]=(el.dataset.view||'800,1000,20').split(',').map(Number);
  const cv=document.createElement('canvas');cv.width=vw;cv.height=vh;cv.setAttribute('role','img');cv.setAttribute('aria-label',el.dataset.label||'Live Spine rig');el.prepend(cv);
  let ctx,ren;try{ctx=new spine.ManagedWebGLRenderingContext(cv,{alpha:true});ren=new spine.SceneRenderer(cv,ctx,false)}catch(e){el.insertAdjacentHTML('beforeend','<p class="tag mono">This browser cannot show live rigs</p>');return}
  const st={sk:null,an:null,t:0,rate:1,bones:false,on:true};S.push(st);
  st.draw=()=>{const g=ctx.gl;g.viewport(0,0,cv.width,cv.height);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);if(!st.sk)return;ren.camera.setViewport(vw,vh);ren.camera.position.x=0;ren.camera.position.y=y0+vh/2;ren.begin();ren.drawSkeleton(st.sk,true);if(st.bones)ren.drawSkeletonDebug(st.sk,true);ren.end()};
  const am=new spine.AssetManager(ctx,'rigs/');am.loadTextureAtlas(name+'.atlas.txt');am.loadJson(name+'.json');
  const go=()=>{if(am.hasErrors())return;if(!am.isLoadingComplete())return setTimeout(go,60);const d=new spine.SkeletonJson(new spine.AtlasAttachmentLoader(am.require(name+'.atlas.txt'))).readSkeletonData(am.require(name+'.json'));st.sk=new spine.Skeleton(d);st.an=d.findAnimation('idle');st.sk.setToSetupPose();st.an.apply(st.sk,0,0,true,null,1,0,0);st.sk.updateWorldTransform(spine.Physics.reset);st.draw()};go();
  new IntersectionObserver(e=>{st.on=e[0].isIntersecting}).observe(el);
  const want=(el.dataset.ctl||'bones').split(','),bar=document.createElement('div');bar.className='ctl';
  if(want.includes('bones'))bar.append(mk('Show bones',false,b=>{st.bones=!st.bones;b.setAttribute('aria-pressed',st.bones);b.textContent=st.bones?'Hide bones':'Show bones';st.draw()}));
  if(want.includes('speed')){const sp=[];[['1×',1],['½×',.5],['¼×',.25]].forEach(([t,r],i)=>{const b=mk(t,i===0,x=>{st.rate=r;sp.forEach(y=>y.setAttribute('aria-pressed',y===x))});sp.push(b);bar.append(b)})}
  if(want.includes('bg')){const bg=[];[['Dark','dark'],['Light','light'],['Reels','reels']].forEach(([t,v],i)=>{const b=mk(t,i===0,x=>{el.dataset.bg=v;bg.forEach(y=>y.setAttribute('aria-pressed',y===x))});bg.push(b);bar.append(b)})}
  el.append(bar);
});
let lt=0;function frame(n){const dt=Math.min(.05,(n-(lt||n))/1000);lt=n;if(!still)S.forEach(st=>{if(!st.sk||!st.on)return;const d=st.an.duration,x=dt*st.rate,t1=(st.t+x)%d;st.an.apply(st.sk,st.t,t1,true,null,1,0,0);st.sk.update(x);st.sk.updateWorldTransform(spine.Physics.update);st.t=t1;st.draw()});requestAnimationFrame(frame)}requestAnimationFrame(frame);
}
