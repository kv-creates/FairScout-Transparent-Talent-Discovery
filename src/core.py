import csv
def run(root):
 players=[('p1',18,42,12,.76),('p2',8,15,5,.81),('p3',25,70,30,.62)];rows=[]
 for pid,events,minutes,opportunities,eff in players:rate=events/max(1,opportunities);score=rate*.6+eff*.4;rows.append({'player':pid,'events':events,'minutes':minutes,'opportunities':opportunities,'efficiency':eff,'context_score':round(score,3),'review':'YES' if score>.6 else 'NO'})
 p=root/'artifacts/scouting_report.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
