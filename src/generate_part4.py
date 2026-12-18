from pathlib import Path
import csv,json,hashlib,math,re
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
FIG=OUT/'figures';FIG.mkdir(exist_ok=True)
D=ROOT/'data/derived'
def read(n):return json.loads((D/(n+'.json')).read_text(encoding='utf8'))
def write(n,s):(OUT/n).write_text(s,encoding='utf8')
def out(n,head,rows):
 with (OUT/('part4_'+n+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows([head,*rows])
def table(head,rows):
 return '\n'.join('| '+' | '.join(map(str,r))+' |' for r in [head,['---']*len(head),*rows])
F,K=read('figshare_results'),read('kaggle_results')
fm,km=[list(csv.DictReader((D/(s+'_features.csv')).open())) for s in ['figshare','kaggle']]
good=lambda r,x:r[x+'_usable'].lower()=='true'
common=lambda r:good(r,'mouse') and good(r,'keyboard')
mouse=[r for r in fm if good(r,'mouse')]
eligF=[r for r in mouse if {z['label'] for z in mouse if z['participant']==r['participant']}=={'0','1'}]
eligK=list(filter(common,km))
assert (len(fm),len(mouse),len(eligF),len(km),len(eligK))==(60,16,12,98,60) and not any(map(common,fm))
def cnt(rows):return [len(rows),len({r['participant'] for r in rows}),sum(r['label']=='0' for r in rows),sum(r['label']=='1' for r in rows)]
elig=[]
for s,allr,sets in [('Figshare',fm,[('Candidates',fm),('Keyboard eligible',[r for r in fm if good(r,'keyboard')]),('Mouse eligible',mouse),('Common',[]),('Separate mouse-only',eligF)]),('Kaggle',km,[('Candidates',km),('Keyboard eligible',[r for r in km if good(r,'keyboard')]),('Mouse eligible',[r for r in km if good(r,'mouse')]),('Common',eligK)])]:
 for stage,subset in sets:elig.append([s,stage,*cnt(subset),len(allr)-len(subset)])
out('dataset_eligibility_results',['Dataset','Stage','Windows','People','Negative','Positive','Excluded from candidates'],elig)
keys=['accuracy','balanced_accuracy','precision','recall','macro_f1']
display={'logistic_regression':'LR','random_forest':'RF','svm':'SVM','dummy':'Dummy'}
pooled=[];fold=[];matrix=[];trace=[];interval=[]
def measures(q):
 (tn,fp),(fn,tp)=q
 z=lambda x,y:x/y if y else 0
 return [(tn+tp)/(tn+fp+fn+tp),(z(tn,tn+fp)+z(tp,tp+fn))/2,z(tp,tp+fp),z(tp,tp+fn),(z(2*tn,2*tn+fn+fp)+z(2*tp,2*tp+fn+fp))/2]
poolhead=['Dataset','Feature group','Model','Status','Windows','People','Negative','Positive',*keys,'Participant mean BA','Bootstrap lower','Bootstrap upper']
foldhead=['Dataset','Feature group','Model','Held-out fold','Windows','Negative','Positive',*keys]
for ds,groups,features,filename in [('Figshare',{'mouse exploration':F['mouse_only_exploratory']},eligF,'figshare_results.json'),('Kaggle',K['modalities'],eligK,'kaggle_results.json')]:
 per=[cnt([r for r in features if r['participant']==g]) for g in sorted({r['participant'] for r in features})]
 for mode,cohort in groups.items():
  for model,m in cohort['models'].items():
   short=display[model];q=m['confusion_matrix'];ms=m['participant_fold_metrics'];avg=m['participant_macro_mean'];ci=m['balanced_accuracy_95pct_cluster_bootstrap']
   assert all(math.isclose(m[k],v) for k,v in zip(keys,measures(q)))
   summed=[[0,0],[0,0]]
   for i,g in enumerate(ms):
    fq=g['confusion_matrix'];nc=[sum(fq[0]),sum(fq[1])];assert [sum(nc),*nc]==[per[i][0],*per[i][2:]]
    assert all(math.isclose(g[k],v) for k,v in zip(keys,measures(fq)))
    fold.append([ds,mode,short,f'{ds[0]}{i+1}',sum(nc),*nc,*[g[k] for k in keys]])
    matrix.append([ds,mode,short,f'{ds[0]}{i+1}',*fq[0],*fq[1]])
    for a in range(2):
     for b in range(2):summed[a][b]+=fq[a][b]
   assert summed==q and all(math.isclose(avg[k],sum(g[k] for g in ms)/len(ms)) for k in keys)
   pooled.append([ds,mode,short,'evaluated',*cnt(features),*[m[k] for k in keys],avg['balanced_accuracy'],*(ci or ['unavailable']*2)])
   matrix.append([ds,mode,short,'pooled',*q[0],*q[1]])
   trace.append([ds,mode,short,'data/derived/'+filename,('mouse_only_exploratory' if ds=='Figshare' else 'modalities.'+mode)+'.models.'+model,'Leave one participant out','Root metrics pooled; participant_fold_metrics; participant_macro_mean; descriptive bootstrap'])
for mode,v in F['modalities'].items():
 assert v['status']=='not_estimable' and v['windows']==0
 pooled.append(['Figshare',mode,'unavailable','not estimable',0,0,0,0,*(['unavailable']*8)])
 trace.append(['Figshare',mode,'unavailable','data/derived/figshare_results.json','modalities.'+mode,'No eligible evaluation','Status only'])
assert len(fold)==36
out('model_performance_results',poolhead,pooled)
out('participant_level_results',foldhead,fold)
out('confusion_matrix_data',['Dataset','Feature group','Model','Scope','TN','FP','FN','TP'],matrix)
out('modality_comparison',poolhead, [r for r in pooled if r[0]=='Kaggle' or r[3]=='not estimable'])
out('result_source_traceability',['Dataset','Feature group','Model','Source','JSON path','Validation','Metrics'],trace)
import sys
if '--documents-only' not in sys.argv:
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 from matplotlib.patches import FancyBboxPatch
 plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':130})
 blue,green,orange='#205781','#23745c','#b05b29'
 def save(fig,n):
  fig.savefig(FIG/(n+'.png'),dpi=165,bbox_inches='tight',facecolor='white',pad_inches=.16);plt.close(fig)
 fig,ax=plt.subplots(figsize=(9,4.5));ax.set(xlim=(0,10),ylim=(0,5));ax.axis('off')
 fa,ka=read('figshare_audit'),read('kaggle_audit')
 rawF={m:sum(r['rows'] for r in fa['files'] if r.get('modality')==m) for m in ['keyboard','mouse']}
 rawK={m:sum(r['rows'] for r in ka['files'] if r['file']==m) for m in ['keyboard','mouse_speed','ratings']}
 for x,c,items in [(0.3,blue,['Figshare v3',f"{rawF['keyboard']:,} keydowns · {rawF['mouse']:,} mouse events",f'{len(fm)} protocol-baseline windows',f'0 keyboard eligible · {len(mouse)} mouse eligible',f'0 common · {len(eligF)} mouse-only windows · {cnt(eligF)[1]} people']),(5.2,green,['Kaggle v1',f"{rawK['keyboard']:,} pairs · {rawK['mouse_speed']:,} speed samples",f"{len(km)} pre-rating candidates",f'{len(km)-len(eligK)} fail joint eligibility',f'{len(eligK)} common windows · {cnt(eligK)[1]} people'])]:
  for i,label in enumerate(items):
   y=4.15-i*.92
   ax.add_patch(FancyBboxPatch((x,y),4.5,.62,boxstyle='round,pad=.025',facecolor=c if i==0 else '#edf4f8',edgecolor=c))
   ax.text(x+2.25,y+.31,label,ha='center',va='center',color='white' if i==0 else '#172a39')
   if i<4:ax.annotate('',(x+2.25,y-.29),(x+2.25,y),arrowprops={'arrowstyle':'->','color':c})
 save(fig,'01_cohort_flow')
 fig,axes=plt.subplots(1,2,figsize=(8,3.3),sharey=True)
 for ax,rs,title in zip(axes,[eligF,eligK],['Figshare mouse-only','Kaggle common']):
  bars=ax.bar(['Class 0','Class 1'],cnt(rs)[2:],color=[blue,orange]);ax.bar_label(bars,padding=2);ax.set(title=title,ylim=(0,55),xlabel='Source-specific label')
 axes[0].set_ylabel('Eligible windows');fig.tight_layout();save(fig,'02_class_distribution')
 pp=[r for r in pooled if r[0]=='Kaggle'];fp=[r for r in pooled if r[0]=='Figshare' and r[3]=='evaluated']
 def metricpanel(n,title,data,xlabels,each,ylab='Balanced accuracy'):
  fig,axes=plt.subplots(1,len(data),figsize=(max(5,3.2*len(data)),3.15),sharey=True,squeeze=False)
  for ax,(label,rows) in zip(axes[0],data):
   for name,color,offset,field in each:
    ax.bar([i+offset for i in range(len(rows))],[r[field] for r in rows],width=.32 if len(each)>1 else .6,label=name,color=color)
   ax.set(title=label,xticks=list(range(len(rows))),xticklabels=xlabels,ylim=(0,1));ax.axhline(.5,color='#888888',lw=.8,ls=':');ax.set_xlabel('Configuration')
  axes[0][0].set_ylabel(ylab)
  if len(each)>1:axes[0][-1].legend(loc='upper right',fontsize=8)
  fig.suptitle(title);fig.tight_layout();save(fig,n)
 groups=[(m,[r for r in pp if r[1]==m]) for m in ['keyboard','mouse','combined']]
 metricpanel('03_model_comparison','Kaggle common cohort · pooled window scores',groups,['LR','RF','SVM','Dummy'],[('BA',blue,0,9)])
 metricpanel('04_pooled_vs_participant','Kaggle common cohort · alternative aggregations',groups,['LR','RF','SVM','Dummy'],[('Pooled',blue,-.17,9),('Equal-person',orange,.17,13)])
 fig,axes=plt.subplots(1,2,figsize=(8,3.1),sharey=True)
 for ax,ds,m in zip(axes,['Figshare','Kaggle'],['mouse exploration','mouse']):
  for model in display.values():
   rs=[r for r in fold if r[:3]==[ds,m,model]];ax.plot([r[3] for r in rs],[r[8] for r in rs],marker='o',label=model)
  ax.set(title=ds+' · mouse-only',xlabel='Held-out fold',ylim=(0,1.03));ax.axhline(.5,color='#888888',ls=':',lw=.8)
 axes[0].set_ylabel('Balanced accuracy');axes[1].legend(fontsize=8);fig.tight_layout();save(fig,'05_participant_performance')
 for ds in ['Figshare','Kaggle']:
  rows=[r for r in matrix if r[0]==ds and r[3]=='pooled'];fig,axes=plt.subplots(len(rows)//4,4,figsize=(9,2.4*(len(rows)//4)),squeeze=False)
  for ax,r in zip(axes.flat,rows):
   vals=[r[4:6],r[6:8]];ax.imshow(vals,vmin=0,vmax=max(max(x[4:]) for x in rows),cmap='Blues')
   for i in range(2):
    for j in range(2):ax.text(j,i,vals[i][j],ha='center',va='center',color='white' if vals[i][j]>.55*max(max(x[4:]) for x in rows) else '#172a39')
   ax.set(title=r[1]+' · '+r[2],xticks=[0,1],yticks=[0,1],xlabel='Predicted',ylabel='True')
  fig.suptitle(ds+' · pooled confusion counts (windows)');fig.tight_layout();save(fig,'06_confusion_'+ds.lower())
 metricpanel('07_modality_comparison','Kaggle · matched modality comparison',[(m,[r for r in pp if r[2]==m]) for m in display.values()],['Keys','Mouse','Both'],[('Pooled',blue,-.17,9),('Equal-person',orange,.17,13)])
if '--charts-only' in sys.argv: raise SystemExit(0)
rawF={m:sum(r['rows'] for r in read('figshare_audit')['files'] if r.get('modality')==m) for m in ['keyboard','mouse']}
pp=[r for r in pooled if r[0]=='Kaggle']
fp=[r for r in pooled if r[0]=='Figshare' and r[3]=='evaluated']
names=['Experimental Overview and Dataset Feasibility','Figshare Experimental Results','Kaggle Experimental Results','Model and Modality Comparison','Participant Level Performance and Error Analysis','Discussion Interpretation and Limitations']
bases=['01_Experimental_Overview_and_Dataset_Feasibility','02_Figshare_Experimental_Results','03_Kaggle_Experimental_Results','04_Model_and_Modality_Comparison','05_Participant_Level_Performance_and_Error_Analysis','06_Discussion_Interpretation_and_Limitations']
metrichead=['Group','Model','Acc.','BA','Prec.','Recall','Macro F1','Mean BA']
fmt=lambda a:[f'{x:.3f}' for x in a]
def metrics(rows):return table(metrichead,[[*r[1:3],*fmt(r[8:14])] for r in rows])
def folds(ds):return table(['Group','Model','Fold','N','Neg.','Pos.','Acc.','BA','Prec.','Recall','Macro F1'],[[*r[1:7],*fmt(r[7:])] for r in fold if r[0]==ds])
def matrices(ds):return table(['Group','Model','TN','FP','FN','TP'],[[*r[1:3],*r[4:]] for r in matrix if r[0]==ds and r[3]=='pooled'])
def fig(n,c):return f'@FIG {n}|{c}'
figures=[
fig('01_cohort_flow','Fig. 1. Separate cohort flows from event records to eligible windows. Figshare uses protocol labels and Kaggle uses subjective ratings.'),
fig('02_class_distribution','Fig. 2. Class distributions in the evaluated cohorts. The same class number represents different outcomes across the two sources.'),
fig('03_model_comparison','Fig. 3. Pooled balanced accuracy by model on the 60 common Kaggle windows from two participants.'),
fig('04_pooled_vs_participant','Fig. 4. Pooled and equally weighted participant balanced accuracy for the Kaggle common cohort.'),
fig('05_participant_performance','Fig. 5. Held-out balanced accuracy for the separate mouse-only evaluations. Panels use different targets and cohorts.'),
fig('06_confusion_figshare','Fig. 6. Pooled confusion matrices for the 12-window Figshare mouse exploration. Cells count windows.'),
fig('06_confusion_kaggle','Fig. 7. Pooled confusion matrices for the 60-window Kaggle common cohort. Cells count windows.'),
fig('07_modality_comparison','Fig. 8. Keyboard, mouse and combined scores for each Kaggle model on the same windows and folds.')]
rq=[
['RQ1','Which indicators, windows and people are supported?','Both feature CSVs and the coverage audits','Answered for the saved rules and sources. The primary common cohort is empty. Eligibility under alternate rules is unknown.'],
['RQ2','How do modalities compare on identical held-out observations?','Kaggle common cohort and modality results','Answered descriptively for two people. The primary comparison is unavailable and performance in a broader population is unresolved.'],
['RQ3','How do participant means and positive errors change interpretation?','Pooled and fold confusion matrices','Answered for the observed cohorts. Mouse LR pooled BA differs from both participant scores and several models miss most positives.'],
['RQ4','Which fields can be omitted and what exposure remains?','Feature selection and data retention documented in Parts 2 and 3','The implementation excludes direct content and context from inputs. Residual disclosure risk and attack resistance were not measured.']]
out('research_question_evidence_matrix',['Question','Focus','Evidence','Answer and limit'],rq)
defs='''# Metric and cohort definitions

Scores use held-out windows from leave-one-participant-out validation. The positive class is the final protocol baseline for Figshare and the at-least-average self-rating for Kaggle. Confusion matrix rows are true classes and columns predicted classes, in order 0 then 1. TN and TP are correct negative and positive classifications. FP is a negative classified as positive and FN is a missed positive.

Accuracy = (TN + TP)/N. Balanced accuracy (BA) = (sensitivity + specificity)/2, with sensitivity = TP/(TP + FN) and specificity = TN/(TN + FP). Positive precision = TP/(TP + FP). Recall equals sensitivity. Macro F1 averages the harmonic means of precision and recall calculated separately for both classes. Undefined precision, recall and F1 use zero in the implementation.

Pooled metrics use the sum of fold matrices. The participant mean gives each held-out person's scalar metric equal weight. F1–F3 and K1–K2 denote ordinal folds within source. Fold counts and class marginals were reconciled with the sorted group order used in the feature tables. No raw participant identifiers are included. Missing comparisons and intervals are marked unavailable.

The primary bootstrap resamples three saved participant BA values 2,000 times with replacement, without model refitting. Its 2.5th and 97.5th percentiles describe this restricted resampling distribution. The secondary two-person experiment supplies no bootstrap interval.
'''
write('part4_metric_definitions.md',defs)
body=[
f'''The experiments assess whether each source supports participant-held-out comparison of keyboard, mouse and combined numerical features. Figshare uses the first and last protocol baselines [25]. Kaggle uses below-average versus at-least-average subjective fatigue [26]. The analyses use separate labels and model fits.

TABLE I. Recorded window eligibility and exclusions
{table(['Source','Stage','Windows','People','Neg.','Pos.','Excluded'],elig)}

The exclusion column is relative to each source's candidate total. Figshare excludes all 60 candidates from the primary comparison. Of 16 mouse-eligible candidates, the both-class requirement removes four more from the separate mouse analysis. Kaggle excludes 38 of its 98 pre-rating candidates under the joint eligibility rule. Thus, the primary comparison is not estimable. The primary mouse exploration and the secondary common comparison support only small-cohort descriptions.

{figures[0]}

{figures[1]}''',
f'''The complete Figshare release subset included {rawF['keyboard']:,} keydown events and {rawF['mouse']:,} mouse events across ten HCI pairs [25]. The complete first baselines contained one keyboard event and the last baselines contained none. No releases were recorded. A keyboard window required at least five keydowns, and a mouse window required at least ten movements. None of the explicitly labeled candidate windows met the keyboard threshold. This is an eligibility failure before training. It does not establish model failure or lack of a keyboard signal in a more suitable recording.

The evaluated cohort contains 12 mouse-only windows from three participants, six per class. Each model used three held-out folds. Table II reports pooled window metrics and a separate equal-participant mean BA. Precision and recall use class 1. The complete fold metrics appear in the participant analysis.

TABLE II. Figshare mouse-only scores
{metrics(fp)}

TABLE III. Figshare pooled confusion counts
{matrices('Figshare')}

The SVM detected five of six positive windows and misclassified two negatives. Logistic regression detected three positives with zero false positives. The accuracy and BA tie conceals these different errors. The dummy's pooled BA differs from its mean fold BA because its predictions and class distributions vary across folds. None of these results estimates a matched keyboard–mouse contrast.

{figures[5]}''',
f'''The secondary experiment retained 60 pre-rating windows from two participants [26]. The two held-out folds have 21 and 39 windows, respectively, with eight and three positive ratings. Overall, 49 ratings were below average and 11 were at least average. Three feature groups were evaluated on identical rows and held-out groups. The mouse predictors summarize recorded speed samples in undocumented source units. Positive outcomes include the average category.

TABLE IV. Kaggle common-cohort scores
{metrics(pp)}

TABLE V. Kaggle pooled confusion counts
{matrices('Kaggle')}

The dummy correctly predicted the 49 negatives and missed all 11 positives. Mouse-only random forest and SVM each missed all positives and produced one false positive. Keyboard logistic regression found six positives with 22 false positives, whereas combined logistic regression found the same number with 32 false positives. An accuracy near 0.8 can therefore coexist with zero positive recall. The fold-specific scores appear in the participant analysis. They describe two people and cannot establish reliable performance in new populations.

{figures[6]}''',
f'''Kaggle provides the controlled comparison across feature groups in this study. Each modality uses the same 60 windows and two participant holdouts. Figshare supplies a separate mouse exploration with different labels and eligibility. Comparing their scores as a modality experiment would confound dataset and cohort differences.

Among secondary configurations, mouse logistic regression has the highest pooled BA (0.605) and macro F1 (0.581). The dummy has the highest accuracy (0.817). Keyboard SVM has the lowest pooled BA (0.392), and combined logistic regression has the lowest accuracy (0.383) and macro F1 (0.362). These rankings depend on the metric. Mouse logistic regression records both held-out BA scores below 0.5. Its pooled advantage therefore does not translate into an equal-participant advantage.

Combined random forest has the highest equal-participant BA (0.528) in the secondary comparison. Its pooled BA (0.464) remains below the dummy's 0.500. Its macro F1 (0.460) exceeds that of the mouse-only forest (0.444), while its pooled BA is lower. With combined features, SVM also has a slightly higher participant mean than its mouse-only counterpart. The comparison shows isolated improvements alongside losses. Fusion has no consistent advantage across measures or learners. The observed ranking does not select a universal model.

{figures[2]}

{figures[7]}''',
f'''Pooled balanced accuracy averages class recalls after summing fold confusion counts. Equal-participant balanced accuracy averages fold balanced accuracies, giving each person equal weight [23]. Because each class can be distributed differently across people, pooling gives different weights to each person's sensitivity and specificity. For Kaggle mouse logistic regression, the pooled value is 0.605 while the equal-person value is 0.438. The two folds are 0.389 and 0.486. This difference follows from aggregation and the opposing class prevalences, without evidence about psychological causes.

TABLE VI. Figshare mouse-only participant folds
{folds('Figshare')}

TABLE VII. Kaggle common-cohort participant folds
{folds('Kaggle')}

F and K identifiers are ordinal held-out folds. The matrix convention is true labels in rows and predicted labels in columns. A false positive is a negative window predicted positive. A false negative is a positive window predicted negative. The pooled matrices are reproduced below for comparison. The companion numerical file also contains every fold matrix. Precision is zero if there are no positive predictions, and all scores shown are rounded only for display.

TABLE VIII. Pooled errors and correct predictions by source
{table(['Source','Group','Model','TN','FP','FN','TP'],[[*r[:3],*r[4:]] for r in matrix if r[3]=='pooled'])}

TABLE IX. Figshare descriptive bootstrap of mean held-out BA
{table(['Model','Mean BA','2.5th percentile','97.5th percentile'],[[r[2],*fmt(r[13:16])] for r in fp])}

The bootstrap resamples the three saved participant BA values 2,000 times with replacement and takes percentile bounds without fitting new models. A constant dummy fold BA yields a degenerate descriptive interval. Window-level variation differs from variation among participants, and overlapping training folds do not provide independent replications. Small-sample validation can understate uncertainty [23]. No population interval is available for the two-person secondary experiment, and the primary intervals should be read only as descriptions of these folds.

{figures[3]}

{figures[4]}''',
'''The first finding is a mismatch between the available event streams and explicitly labeled baseline periods. The second is that a matched comparison can be executed in the secondary source, but neither pooled scores nor the variation of two folds establishes useful reliability across people. Weak positive recall and disagreement between aggregation choices warrant particular caution.

### Research questions
RQ1 is answered for the selected releases and thresholds. Figshare provides coordinate-based mouse features where movement is available, but keyup-dependent features are absent and no common keyboard–mouse observations qualify. Kaggle supplies paired keystrokes and mouse-speed samples for a matched comparison, with no calibrated speed unit or acquired trajectory data. RQ2 is addressed descriptively only in Kaggle. The three feature sets were compared on the same windows, and fusion offered isolated metric improvements without a consistent advantage. RQ3 is answered for the saved cohorts. Positive errors and the equal-person mean change the reading of pooled accuracy and BA. Reliable population uncertainty remains unresolved. RQ4 is answered as an inventory of excluded fields and retained records. The implementation did not measure disclosure risk.

### Relation to prior work
Typing behavior has been studied under sleep inertia and naturalistic office work [5], [6]. Our primary absence of keyboard windows is a coverage result under protocol baselines, so it does not contradict sensitivity of typing measures in those settings. Mouse-based fatigue studies using vertical movement and clicks have access to signals absent from the selected secondary data [11]. Multimodal affect work shares the secondary source but uses a different outcome and does not serve as an independent replication [18]. Record-wise identity confounding observed in repeated-measures studies motivates testing on people absent from training [21], [22].

### Threats to validity
For internal validity, participant separation and training-fold preprocessing reduce leakage. Selection into eligibility may still track activity level or tasks. Explicit baselines operationalize a protocol contrast, while subjective ratings can have different meanings across participants. Label calibration and cross-device synchronization remain unverified. The available streams also differ in event granularity and in the type of mouse information they preserve. These are measurement and construct limitations. Generalization is limited by two or three people, fixed baseline models, no hyperparameter search and no external validation. Class imbalance and sparse positive windows increase metric sensitivity to individual predictions. No significance test supports claims of superiority.

### Privacy and practical implications
Key identities, typed content, raw positions, timestamps and contextual fields are excluded from model inputs. Local raw files and aggregate patterns still carry exposure. The project demonstrates minimization and does not implement a differential privacy mechanism [20] or establish anonymity. A future consented study could predefine a validated outcome, record synchronized input events in labeled intervals, collect more participants and reserve an external cohort. A registered analysis could compare modalities on common observations, examine sensitivity to the window rules and separately test disclosure risk. The present evidence supports feasibility assessment and data-design improvements. Clinical deployment remains outside the evidence base.'''
]
# Independent source-specific results include their complete held-out scores.
individual=body.copy()
individual[1]+='\n\nTABLE VI. Figshare participant results\n'+folds('Figshare')
individual[2]+='\n\nTABLE VII. Kaggle participant results\n'+folds('Kaggle')

from zipfile import ZipFile,ZIP_DEFLATED
from copy import deepcopy
import sys
from lxml import etree as E
from PIL import Image
sys.path.insert(0,str(ROOT/'scripts'))
from build_ieee_manuscript import para,sect_break,el,sub,NS,WP,A,PIC,R,PKG
src=(ROOT/'docs/parts/part1_research_foundation.md').read_text(encoding='utf8');refs=dict(re.findall(r'^\[(\d+)\] (.+)$',src,re.M))
with ZipFile(ROOT/'IEEE FORMAT/conference-template-a4.docx') as z:original={n:z.read(n) for n in z.namelist()}
def build(base,title,txt):
 table_number=iter(['I','II','III','IV','V','VI','VII','VIII','IX','X'])
 figure_number=iter(range(1,20))
 txt=re.sub(r'^TABLE [IVX]+\.',lambda _: 'TABLE '+next(table_number)+'.',txt,flags=re.M)
 txt=re.sub(r'(?<=\|)Fig\. \d+\.',lambda _: 'Fig. '+str(next(figure_number))+'.',txt)
 used=sorted(set(map(int,re.findall(r'\[(\d+)\]',txt))))
 if used:txt+='\n\n## References'+''.join('\n\n['+str(i)+'] '+refs[str(i)] for i in used)
 info=[src.splitlines()[0][2:],title,*src.splitlines()[3:5]]
 source=txt
 for n,cap in re.findall(r'^@FIG ([^|]+)\|(.+)$',txt,re.M):source=source.replace('@FIG '+n+'|'+cap,'!['+cap+'](figures/'+n+'.png)\n\n'+cap)
 write(base+'.md','# '+info[0]+'\n\n## '+'\n\n'.join(info[1:])+'\n\n'+source+'\n')
 parts=original.copy();root=E.fromstring(parts['word/document.xml']);b=root.find('w:body',NS)
 sections=[deepcopy(q) for q in root.findall('.//w:sectPr',NS)]
 rel=E.fromstring(parts['word/_rels/document.xml.rels'])
 types=E.fromstring(parts['[Content_Types].xml'])
 if not any(c.get('Extension')=='png' for c in types):E.SubElement(types,'{'+types.nsmap[None]+'}Default',Extension='png',ContentType='image/png')
 for c in list(b):b.remove(c)
 for v,st in zip(info,['papertitle','Author','Author','Author']):b.append(para(v,st,align='center'))
 sect_break(b,sections[0]);wide=False;tbl=None;figid=0
 def switch(new):
  nonlocal wide
  if new!=wide:sect_break(b,sections[4 if wide else 3]);wide=new
 def image(n,caption):
  nonlocal figid
  figid+=1
  f=FIG/(n+'.png');w,h=Image.open(f).size
  cx=int(min(6.68,4.65*w/h)*914400);cy=int(cx*h/w)
  q=para('','BodyText',keep=True,align='center');b.append(q)
  inline=E.SubElement(sub(sub(q,'r'),'drawing'),'{'+WP+'}inline')
  E.SubElement(inline,'{'+WP+'}extent',cx=str(cx),cy=str(cy));E.SubElement(inline,'{'+WP+'}docPr',id=str(figid+100),name=n,descr=caption)
  g=E.SubElement(inline,'{'+A+'}graphic');gd=E.SubElement(g,'{'+A+'}graphicData',uri=PIC)
  pic=E.SubElement(gd,'{'+PIC+'}pic');nv=E.SubElement(pic,'{'+PIC+'}nvPicPr');E.SubElement(nv,'{'+PIC+'}cNvPr',id='0',name=n);E.SubElement(nv,'{'+PIC+'}cNvPicPr')
  fill=E.SubElement(pic,'{'+PIC+'}blipFill');rid='rIdPart4Image'+str(figid);E.SubElement(fill,'{'+A+'}blip',{'{'+R+'}embed':rid});stretch=E.SubElement(fill,'{'+A+'}stretch');E.SubElement(stretch,'{'+A+'}fillRect')
  sp=E.SubElement(pic,'{'+PIC+'}spPr');x=E.SubElement(sp,'{'+A+'}xfrm');E.SubElement(x,'{'+A+'}off',x='0',y='0');E.SubElement(x,'{'+A+'}ext',cx=str(cx),cy=str(cy));geom=E.SubElement(sp,'{'+A+'}prstGeom',prst='rect');E.SubElement(geom,'{'+A+'}avLst')
  E.SubElement(rel,'{'+PKG+'}Relationship',Id=rid,Type=R+'/image',Target='media/'+n+'.png');parts['word/media/'+n+'.png']=f.read_bytes()
  b.append(para(caption,'figurecaption',no_number=True))
 for l in txt.splitlines():
  if not l.strip():continue
  if l.startswith('@FIG '):
   tbl=None;switch(True);image(*l[5:].split('|',1));continue
  if l.startswith('TABLE '):
   tbl=None;switch(True);b.append(para(l,'tablehead',keep=True,no_number=True));continue
  if l.startswith('|'):
   if re.match(r'^\|\s*---',l):continue
   vals=l.strip('|').split('|');new=tbl is None
   weights=[1.9 if i==0 else 1.25 if i==1 else 1 for i in range(len(vals))];width=[int(9900*x/sum(weights)) for x in weights]
   if new:
    tbl=el('tbl');pr=sub(tbl,'tblPr');sub(pr,'tblW',w=sum(width),type='dxa');sub(pr,'tblLayout',type='fixed');bo=sub(pr,'tblBorders')
    for k in ['top','bottom','insideH']:sub(bo,k,val='single',sz=4,color='B8C2CB')
    grid=sub(tbl,'tblGrid')
    for w in width:sub(grid,'gridCol',w=w)
    b.append(tbl)
   tr=sub(tbl,'tr');pr=sub(tr,'trPr');sub(pr,'cantSplit')
   if new:sub(pr,'tblHeader')
   for v,w in zip(vals,width):
    c=sub(tr,'tc');pr=sub(c,'tcPr');sub(pr,'tcW',w=w,type='dxa')
    if new:sub(pr,'shd',fill='E8F0F5')
    c.append(para(v.strip(),'tablecolhead' if new else 'tablecopy',align='start',no_number=True,keep=new))
   continue
  tbl=None;switch(False)
  st='Heading2' if l.startswith('### ') else 'Heading1' if l.startswith('## ') else 'references' if re.match(r'^\[\d+\]',l) else 'BodyText'
  b.append(para(l.lstrip('# '),st,keep=st.startswith('Heading'),no_number=True))
 end=deepcopy(sections[4 if wide else 3])
 t=end.find('w:type',NS)
 if t is None:t=el('type',val='continuous');end.insert(0,t)
 b.append(end)
 def xml(e):return E.tostring(e,encoding='UTF-8',xml_declaration=True)
 parts['word/document.xml']=xml(root);parts['word/_rels/document.xml.rels']=xml(rel);parts['[Content_Types].xml']=xml(types)
 for k in parts:
  if re.match(r'word/footer\d+.xml',k):
   q=E.fromstring(parts[k])
   for c in list(q):q.remove(c)
   q.append(el('p'));parts[k]=xml(q)
 with ZipFile(OUT/(base+'.docx'),'w',ZIP_DEFLATED) as z:
  for k,v in parts.items():z.writestr(k,v)
for base,n,t in zip(bases,names,individual):build(base,n,t)
build('part4_experimental_results_and_discussion','Part 4 — Experimental Results, Analysis and Discussion','\n\n'.join('## '+i+'. '+n+'\n\n'+t for i,n,t in zip(['I','II','III','IV','V','VI'],names,body)))
