export function synthetic(kind,n=12){
  if(!Number.isInteger(n)||n<4)throw Error("n must be >=4");
  let edges=[];
  if(kind==="path")for(let i=0;i<n-1;i++)edges.push([i,i+1]);
  else if(kind==="ring")for(let i=0;i<n;i++)edges.push([i,(i+1)%n]);
  else if(kind==="wheel"){for(let i=1;i<n;i++){edges.push([0,i],[i,i===n-1?1:i+1]);}}
  else if(kind==="star")for(let i=1;i<n;i++)edges.push([0,i]);
  else if(kind==="tree")for(let i=1;i<n;i++)edges.push([Math.floor((i-1)/2),i]);
  else if(kind==="mesh"){
    const width=Math.ceil(Math.sqrt(n));
    for(let i=0;i<n;i++){if(i+1<n&&i%width!==width-1)edges.push([i,i+1]);if(i+width<n)edges.push([i,i+width]);}
  }else if(kind==="small-world"){
    for(let i=0;i<n;i++)edges.push([i,(i+1)%n]);
    const candidates=[];
    for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)if(v-u!==1&&v-u!==n-1)candidates.push([u,v]);
    let state=88;
    for(let i=0;i<Math.floor(n/2)&&candidates.length;i++){
      state=(Math.imul(1664525,state)+1013904223)>>>0;
      edges.push(candidates.splice(state%candidates.length,1)[0]);
    }
  }else throw Error("Unknown topology");
  return {n,edges};
}
export function experiment(g,failed,source,target){
  const adj=new Map();
  for(let i=0;i<g.n;i++)if(!failed.has(i))adj.set(i,[]);
  for(const [u,v] of g.edges)if(adj.has(u)&&adj.has(v)){adj.get(u).push(v);adj.get(v).push(u);}
  for(const a of adj.values())a.sort((a,b)=>a-b);
  const seen=new Set(),sizes=[];
  for(const root of adj.keys()){
    if(seen.has(root))continue;
    const queue=[root];seen.add(root);
    for(let i=0;i<queue.length;i++)for(const v of adj.get(queue[i]))if(!seen.has(v)){seen.add(v);queue.push(v)}
    sizes.push(queue.length);
  }
  let path=null;
  if(adj.has(source)&&adj.has(target)){
    const q=[source],p=new Map([[source,null]]);
    for(let i=0;i<q.length;i++){
      const u=q[i];
      if(u===target){path=[];let x=u;while(x!==null){path.push(x);x=p.get(x)}path.reverse();break;}
      for(const v of adj.get(u))if(!p.has(v)){p.set(v,u);q.push(v)}
    }
  }
  const n=adj.size,m=[...adj.values()].reduce((s,a)=>s+a.length,0)/2;
  return {total_vertices:g.n,active_vertices:n,active_edges:m,components:sizes.length,largest_component:Math.max(0,...sizes),cycle_rank:m-n+sizes.length,reachable_pair_fraction:n<2?null:sizes.reduce((a,s)=>a+s*(s-1),0)/(n*(n-1)),path,hops:path===null?null:path.length-1};
}

export function compare(kind,n,failed,source,target){
  const g=synthetic(kind,n),r=experiment(g,failed,source,target);
  const a=r.active_vertices;
  return {topology:kind,initial_edges:g.edges.length,
    active_vertices:a,active_edges:r.active_edges,components:r.components,
    largest_component:r.largest_component,cycle_rank:r.cycle_rank,
    reachable_pair_fraction:r.reachable_pair_fraction,
    original_pair_retention:a<2?0:(r.reachable_pair_fraction??0)*(a*(a-1)/(n*(n-1))),
    path:r.path,hops:r.hops};
}
