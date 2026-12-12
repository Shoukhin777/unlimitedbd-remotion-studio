// Created and owned by Shoukhin.
import React from 'react';
import {AbsoluteFill, Composition, Sequence, useCurrentFrame, interpolate, registerRoot} from 'remotion';
const Card=({title,color,durationInFrames})=>{
 const f=useCurrentFrame();
 const fade=Math.min(12,Math.max(1,Math.floor(durationInFrames/3)));
 const opacity=durationInFrames<3?1:Math.min(interpolate(f,[0,fade],[0,1],{extrapolateRight:'clamp'}),interpolate(f,[durationInFrames-fade,durationInFrames],[1,0],{extrapolateLeft:'clamp'}));
 return <AbsoluteFill style={{backgroundColor:color,alignItems:'center',justifyContent:'center',color:'white',fontFamily:'sans-serif',fontSize:64,padding:80,textAlign:'center',opacity}}>{title}</AbsoluteFill>;
};
const Cards=({cards})=><AbsoluteFill style={{backgroundColor:'#101820'}}>{cards.map((c,i)=><Sequence key={i} from={c.from} durationInFrames={c.durationInFrames}><Card {...c}/></Sequence>)}</AbsoluteFill>;
const defaults={fps:30,width:1280,height:720,durationInFrames:60,cards:[{title:'Example',from:0,durationInFrames:60,color:'#14304F'}]};
const Root=()=> <Composition id="UBDCards" component={Cards} fps={30} width={1280} height={720} durationInFrames={60} defaultProps={defaults} calculateMetadata={({props})=>({fps:props.fps,width:props.width,height:props.height,durationInFrames:props.durationInFrames})}/>;
registerRoot(Root);
