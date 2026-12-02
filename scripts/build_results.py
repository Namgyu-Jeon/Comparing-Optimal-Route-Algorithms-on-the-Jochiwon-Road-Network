"""Rebuild portfolio tables and figures from the archived public team results.

Usage: python scripts/build_results.py
Requires matplotlib for PNG figures; no simulation timings are generated here.
"""
from pathlib import Path
import csv
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'results' / 'raw'
FIG = ROOT / 'figures'
SHA = '8af1da9b4cb3c76c30a0fba58e74c6b32f0f5fbd'
NAMES = {'dfs': 'DFS enumeration', 'dijkstra': 'Dijkstra', 'astar': 'A*', 'cch': 'CCH', 'lpa': 'LPA*'}
COLORS = {'dfs': '#6b7280', 'dijkstra': '#2563eb', 'astar': '#ea790f', 'cch': '#8854d0', 'lpa': '#0796a5'}


def read_json(name):
    return json.loads((RAW / name).read_text(encoding='utf-8-sig'))


def read_csv(name):
    with (RAW / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join(['---'] * len(head)) + ' |'] +
                     ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows])


def main():
    FIG.mkdir(exist_ok=True)
    normal = read_csv('normal-summary.csv')
    runs = read_csv('normal-runs.csv')
    traffic_runs = read_csv('traffic-runs.csv')
    meta = read_json('study-meta.json')
    traffic = read_json('traffic-index.json')
    demo = read_json('demo-r5000.json')
    congestion = read_json('traffic-route-2.json')
    route3 = read_json('traffic-route-3.json')
    extension = read_csv('scaling-5-to-30km.csv')
    assert len(runs) == 5625 and len(traffic_runs) == 135
    assert not meta['log']['mismatches']
    assert all(r['status'] == 'SUCCESS' for r in traffic_runs)
    labels = ['n10', 'r500', 'r1000', 'r2000', 'r3000', 'r5000']
    chosen = [r for r in normal if r['track'] == '2' and r['size_label'] in labels]
    parts = ['# Result summary', '',
             'These are archived measurements from the team repository, not new benchmark runs. '
             'Computation times below are in milliseconds; vehicle travel times have their own units. Tables and figures are rebuilt by `scripts/build_results.py`.', '',
             '## 1. Growing-route benchmark', '',
             'The time is the median of each route\'s five-run median. Route endpoints vary with size; '
             'these rows cannot isolate the effect of node count. DFS timeout values remain in the time summary.', '',
             table(['Size', 'Nodes', 'Method', 'Time (ms)', 'Unique nodes', 'Timeout fraction'],
                   [[r['size_label'],r['graph_nodes'],NAMES[r['algorithm']],r['median_ms'],r['median_unique'],r['timeout_ratio']] for r in chosen]), '',
             '## 2. Presentation demonstration: the same 5 km map', '',
             'These values belong to the saved animation traces, not the aggregate benchmark table. '
             'CCH values include only the prepared route search.', '',
             table(['Route', 'Straight-line separation (m)', 'A* (ms)', 'CCH search (ms)', 'A* unique nodes', 'CCH unique nodes'],
                   [[i+1, f"{p['od']['straightM']:.2f}", f"{p['runs']['astar']['searchMs']:.4f}", f"{p['runs']['cch']['searchMs']:.4f}",
                     p['runs']['astar']['uniqueVisited'],p['runs']['cch']['uniqueVisited']] for i,p in enumerate(demo['pairs'])]), '',
             '## 3. CCH preparation, outside normal search timers', '',
             table(['Size', 'Nodes', 'Topology preparation (ms)', 'Initial weight customization (ms)', 'Shortcut count'],
                   [[r['sizeLabel'], r['nodes'],f"{r['prepMs']:.4f}",f"{r['customizeMs']:.4f}",r['shortcuts']] for r in meta['log']['cch']]), '',
             '## 4. Changed traffic: summary across three routes', '',
             'Each route has five measured responses. The table takes a median across the three route medians. '
             'CCH includes the weight update and route search; LPA* includes repairing its existing plan. '
             'Both exclude their initial preparation. Component medians need not add to the median total.', '',
             table(['Scenario', 'Method', 'Response (ms)', 'CCH update (ms)', 'CCH search (ms)', 'Unique nodes'],
                   [[r['scenario'],NAMES[r['algorithm']],f"{r['searchMs']:.4f}",
                     '-' if r['customizeMs'] is None else f"{r['customizeMs']:.4f}",
                     '-' if r['queryMs'] is None else f"{r['queryMs']:.4f}",r['visited']] for r in traffic['summary']]), '',
             '## 5. Route 2: a longer route can save travel time', '',
             'Saved congestion demonstration, separate from the aggregate summary.', '',
             table(['Choice', 'Length (km)', 'Estimated travel (minutes)'],[
                 ['Original route, normal conditions',f"{congestion['normal']['lengthM']/1000:.3f}",f"{congestion['normal']['timeS']/60:.3f}"],
                 ['Original route, after congestion',f"{congestion['normal']['lengthM']/1000:.3f}",f"{congestion['cases'][0]['normalRouteNowS']/60:.3f}"],
                 ['New route, after congestion',f"{congestion['cases'][0]['runs']['astar']['lengthM']/1000:.3f}",f"{congestion['cases'][0]['runs']['astar']['timeS']/60:.3f}"]]), '',
             '## 6. Selected-route comparisons', '',
             table(['Graph', 'Route', 'DFS (ms)', 'Dijkstra (ms)', 'A* (ms)'],
                   [[label, '1', f"{p['runs']['dfs']['searchMs']:.4f}", f"{p['runs']['dijkstra']['searchMs']:.4f}", f"{p['runs']['astar']['searchMs']:.4f}"]
                    for label,p in [(k,read_json(f'demo-{k}.json')['pairs'][0]) for k in ['n10','r500','r2000']]]), '',
             'The r2000 DFS value is a timeout, not completed execution. These saved route traces differ from the aggregate benchmark.', '',
             table(['Traffic condition', 'Route', 'A* (ms)', 'CCH (ms)', 'LPA* (ms)'],
                   [[case['scenario'], route, *[f"{case['runs'][a]['searchMs']:.4f}" for a in ['astar','cch','lpa']]]
                    for route,d in [(2,congestion),(3,route3)] for case in d['cases']]), '',
             '## 7. Archived 5–30 km extension', '',
             'This is a separate summary archive, not part of the pinned main benchmark. Its 5 km graph contains 4,291 nodes rather than 4,006. '
             'The pairedMs column is the archived paired gap statistic, not the subtraction of the two displayed algorithm summary times. '
             'Individual paired runs, graph-generation code, and runtime metadata are unavailable in this archive.', '',
             table(['Condition', 'Radius (km)', 'Nodes', 'Route distance (km)', 'Archived paired gap (ms)'],
                   [[r['condition'],r['km'],r['nodes'],r['routeKm'],r['pairedMs']] for r in extension]), '',
             '## 8. What was checked', '',
             f'- {len(runs):,} normal raw rows and {len(traffic_runs):,} traffic raw rows are archived.',
             '- The archived normal run log lists zero distance mismatches against Dijkstra. This is a recorded check, not a new independent proof.',
             '- All 135 archived traffic response rows report success.',
             '- The extension fit is descriptive, not a complexity proof. No industry-wide speedup is inferred.', '',
             'See [methodology](../docs/methodology.md) for the measurement boundaries.' ]
    (ROOT/'results/result-summary.md').write_text('\n'.join(parts)+'\n',encoding='utf-8',newline='\n')
    manifest = {str(p.relative_to(ROOT)).replace('\\','/'):{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size,
                'origin': 'separate project extension summary; not the pinned upstream benchmark' if p.name=='scaling-5-to-30km.csv' else 'pinned team repository'}
                for p in sorted(RAW.iterdir()) if p.is_file()}
    (ROOT/'results/source-manifest.json').write_text(json.dumps({'upstream_commit':SHA,'files':manifest},indent=2)+'\n',encoding='utf-8',newline='\n')

    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.collections import LineCollection
    import math
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,
                         'figure.facecolor':'white','axes.titleweight':'bold','savefig.facecolor':'white'})
    def save(fig, name):
        fig.savefig(FIG/name,dpi=170,bbox_inches='tight');plt.close(fig)

    # Ordinary axes preserve the measured scale; no inferred complexity class.
    fig, axs = plt.subplots(1,2,figsize=(13,4.7),layout='constrained')
    for ax,track,title in zip(axs,['1','2'],['Fixed route endpoints','Routes chosen for each map size']):
        for a in ['dijkstra','astar']:
            rr=[r for r in normal if r['track']==track and r['size_label'].startswith('r')]
            rr=[r for r in rr if r['algorithm']==a]
            ax.plot([int(r['graph_nodes']) for r in rr],[float(r['median_ms']) for r in rr],'-o',label=NAMES[a],color=COLORS[a])
        ax.set(title=title,xlabel='Intersections in the graph',ylabel='Recorded search time (ms)');ax.grid(alpha=.18);ax.legend()
    fig.suptitle('Graph size and route choice must be read together',fontsize=16)
    save(fig,'scaling-comparison.png')

    fig,axs=plt.subplots(1,2,figsize=(11,4.5),layout='constrained')
    for ax,i in zip(axs,[1,2]):
        p=demo['pairs'][i]
        vals=[p['runs'][a]['searchMs'] for a in ['astar','cch']]
        bars=ax.bar(['A*','CCH'],vals,color=[COLORS['astar'],COLORS['cch']],width=.55)
        ax.bar_label(bars,fmt='%.4f ms',padding=5);ax.set_ylim(0,max(vals)*1.3)
        ax.set(title=f"Route {i+1}: {p['od']['straightM']/1000:.3f} km straight-line",ylabel='Prepared search time (ms)')
    fig.suptitle('CCH can win or lose on the same map',fontsize=16)
    save(fig,'cch-route-comparison.png')

    fig,ax=plt.subplots(figsize=(10,4.7),layout='constrained')
    for j,a in enumerate(['astar','cch','lpa']):
        rr=[next(r for r in traffic['summary'] if r['scenario']==s and r['algorithm']==a) for s in ['congestion','closure','both']]
        bars=ax.bar([i+(j-1)*.24 for i in range(3)],[r['searchMs'] for r in rr],width=.23,label=NAMES[a],color=COLORS[a])
        ax.bar_label(bars,fmt='%.2f',padding=3,fontsize=10)
    ax.set_xticks(range(3),['Congestion','Closure','Both']);ax.set(ylabel='Changed-traffic response time (ms)',title='Reusing work has a cost: no universal winner');ax.legend();ax.set_ylim(0,4.2)
    save(fig,'traffic-comparison.png')

    fig,ax=plt.subplots(figsize=(10,4.7),layout='constrained')
    c=congestion['cases'][0]; r=c['runs']['astar']
    vals=[congestion['normal']['timeS']/60,c['normalRouteNowS']/60,r['timeS']/60]
    bars=ax.bar(['Original route\nnormal traffic','Original route\nafter congestion','New route\nafter congestion'],vals,color=['#64748b','#ef4444','#059669'],width=.6)
    ax.bar_label(bars,labels=[f'{v:.2f} min' for v in vals],padding=6);ax.set_ylim(0,23)
    ax.set(title='A longer route can be faster after congestion',ylabel='Estimated vehicle travel time (minutes)')
    save(fig,'travel-time-detour.png')

    # Map drawn from archived public OSM-derived geometry; no tile downloads.
    graph=read_json('road-graph.json');lat0=graph['meta']['center'][0]; coslat=math.cos(math.radians(lat0))
    def geometry(e):
        start,end=graph['geomStart'][e:e+2];coords=graph['geom']
        u,v=graph['from'][e],graph['to'][e]
        return [(graph['lng'][u]*coslat,graph['lat'][u])] + [(coords[k+1]*coslat,coords[k]) for k in range(start,end,2)] + [(graph['lng'][v]*coslat,graph['lat'][v])]
    fig,axs=plt.subplots(1,2,figsize=(12,7),layout='constrained')
    for ax,edges,title in zip(axs,[congestion['normal']['pathEdges'],r['pathEdges']],['Original route: 3.805 km','New route: 4.490 km']):
        ax.add_collection(LineCollection([geometry(e) for e in congestion['edgeIds']],colors='#d4d7da',linewidths=.55))
        ax.add_collection(LineCollection([geometry(e) for ch in c['changes'] for e in ch['edges']],colors='#e65a62',linewidths=1.2,alpha=.7))
        ax.add_collection(LineCollection([geometry(e) for e in edges],colors='#111827',linewidths=2.5))
        for name,node in [('Start',congestion['od']['source']),('End',congestion['od']['target'])]:
            x,y=graph['lng'][node]*coslat,graph['lat'][node];ax.plot(x,y,'o',color='#111827',ms=6);ax.annotate(name,(x,y),xytext=(4,5),textcoords='offset points',fontweight='bold')
        ax.autoscale();ax.set_aspect('equal');ax.axis('off');ax.set_title(title)
    fig.suptitle('Same road network, different travel-time costs',fontsize=17)
    fig.supxlabel('Red: congestion-affected roads  |  Black: selected route\nMap data: OpenStreetMap contributors (ODbL) — openstreetmap.org/copyright',fontsize=10)
    save(fig,'jochiwon-detour.png')

    # Explore all archived workloads; do not select a fit as a complexity proof.
    fig,ax=plt.subplots(figsize=(10,5.2))
    fig.subplots_adjust(left=.15,right=.98,bottom=.16,top=.89)
    conditions=[('fixed','Fixed endpoints','#64748b'),('growing','Longer routes with map growth','#2563eb'),('logarithmic_workload','Selected intermediate workload','#8854d0')]
    for condition,label,color in conditions:
        rr=[r for r in extension if r['condition']==condition]
        ax.plot([int(r['nodes']) for r in rr],[float(r['pairedMs']) for r in rr],'-o',label=label,color=color)
    ax.set(xlabel='Intersections in the extension graph',ylabel='Archived paired time gap (ms)',title='The workload changes the apparent scaling trend')
    ax.grid(alpha=.18);ax.legend();save(fig,'extension-workloads.png')
    rr=[r for r in extension if r['condition']=='logarithmic_workload']
    x=[int(r['nodes']) for r in rr];z=[math.log(n) for n in x];y=[float(r['pairedMs']) for r in rr]
    zm,ym=sum(z)/len(z),sum(y)/len(y)
    slope=sum((a-zm)*(b-ym) for a,b in zip(z,y))/sum((a-zm)**2 for a in z);intercept=ym-slope*zm
    fit=[slope*a+intercept for a in z];r2=1-sum((a-b)**2 for a,b in zip(y,fit))/sum((a-ym)**2 for a in y)
    fig,ax=plt.subplots(figsize=(10,5.2))
    fig.subplots_adjust(left=.15,right=.98,bottom=.16,top=.89)
    xx=[x[0]+(x[-1]-x[0])*i/150 for i in range(151)]
    ax.plot(xx,[slope*math.log(a)+intercept for a in xx],'--',color='#8854d0',label=f'Logarithmic fit to this workload (R² = {r2:.3f})')
    ax.scatter(x,y,s=42,color='#193c50',label='Archived paired gap',zorder=3)
    ax.set(xlabel='Intersections in the extension graph',ylabel='Archived paired time gap (ms)',title='A* and Dijkstra: one selected 5–30 km workload');ax.grid(alpha=.18);ax.legend()
    save(fig,'extension-log-fit.png')
    (ROOT/'results/extension-fit.json').write_text(json.dumps({'model':'paired_gap_ms = a * ln(nodes) + b','condition':'logarithmic_workload','a':slope,'b':intercept,'r_squared':r2,'points':len(x),'scope':'descriptive fit to a summary archive; not an algorithmic complexity claim'},indent=2)+'\n',encoding='utf-8',newline='\n')
    print(f'Built 7 figures; {len(runs)} normal rows, {len(traffic_runs)} traffic rows, {len(extension)} extension summaries; descriptive fit R²={r2:.6f}.')


if __name__ == '__main__':
    main()
