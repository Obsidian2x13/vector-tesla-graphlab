export function synthetic(kind,n=12){
  if(!Number.isInteger(n)||n<4)throw Error("n must be >=4");
  let edges=[];
  if(kind==="path")for(let i=0;i<n-1;i++)edges.push([i,i+1]);
  else if(kind==="ring")for(let i=0;i<n;i++)edges.push([i,(i+1)%n]);
  else if(kind==="wheel"){for(let i=1;i<n;i++){edges.push([0,i],[i,i===n-1?1:i+1]);}}
  else throw Error("Unknown topology");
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
