"""Execute this notebook's Python cells sequentially without a socket-based kernel.

Used only where the sandbox denies Jupyter/ZMQ socket binding. Outputs are real
Python results; metadata distinguishes this method from a Jupyter Run All.
"""
from pathlib import Path
import ast,base64,contextlib,hashlib,io,json,os,sys,time,traceback,uuid
import nbformat
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parents[1]
p=root/'notebooks'/'SpaceX-Machine-Learning-Prediction-Part-5-v1.ipynb'
nb=nbformat.read(p,as_version=4)
nb.nbformat_minor=5
seen=set()
for i,c in enumerate(nb.cells):
    c.id='ml-'+uuid.uuid5(uuid.NAMESPACE_URL, f'{p.name}:{i}:{c.source}').hex[:16]
    assert c.id not in seen;seen.add(c.id)
    if c.cell_type!='code':
        c.pop('outputs',None);c.pop('execution_count',None)
    else:
        c.outputs=[];c.execution_count=None
nbformat.validate(nb)
os.chdir(p.parent)
namespace={'__name__':'__main__','__file__':str(p)}
execution_log=[]
count=0
start=time.time()
for index,cell in enumerate(nb.cells):
    if cell.cell_type!='code' or not cell.source.strip():continue
    count+=1;cell.execution_count=count
    outputs=[]
    out=io.StringIO();err=io.StringIO()
    def show(*args,**kwargs):
        for num in plt.get_fignums():
            fig=plt.figure(num);b=io.BytesIO();fig.savefig(b,format='png',dpi=150,bbox_inches='tight')
            outputs.append(nbformat.v4.new_output('display_data',data={'image/png':base64.b64encode(b.getvalue()).decode()}))
        plt.close('all')
    plt.show=show
    t=time.time()
    result=None
    try:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
            tree=ast.parse(cell.source,filename=f'{p.name}:cell{index}')
            if tree.body and isinstance(tree.body[-1],ast.Expr):
                expr=tree.body.pop()
                exec(compile(tree,f'{p.name}:cell{index}','exec'),namespace)
                result=eval(compile(ast.Expression(expr.value),f'{p.name}:cell{index}','eval'),namespace)
            else:exec(compile(tree,f'{p.name}:cell{index}','exec'),namespace)
        if out.getvalue():outputs.insert(0,nbformat.v4.new_output('stream',name='stdout',text=out.getvalue()))
        if err.getvalue():outputs.append(nbformat.v4.new_output('stream',name='stderr',text=err.getvalue()))
        if result is not None:
            data={'text/plain':repr(result)}
            if hasattr(result,'_repr_html_'):
                html=result._repr_html_()
                if html is not None:data['text/html']=html
            outputs.append(nbformat.v4.new_output('execute_result',execution_count=count,data=data))
        cell.outputs=outputs
        execution_log.append({'cell_index':index,'execution_count':count,'seconds':round(time.time()-t,3),'stderr':err.getvalue(),'status':'passed'})
        print(f'Cell {index} passed in {time.time()-t:.2f}s',flush=True)
    except Exception as exc:
        cell.outputs=outputs+[nbformat.v4.new_output('error',ename=type(exc).__name__,evalue=str(exc),traceback=traceback.format_exc().splitlines())]
        nbformat.write(nb,p)
        raise
    nbformat.write(nb,p)
nb.metadata['execution_audit']={
    'method':'direct sequential Python cell execution with captured stdout/stderr and Matplotlib outputs',
    'jupyter_kernel_verified':False,
    'kernel_limitation':'Jupyter/ipykernel could not bind ZMQ socket: Operation not permitted (IPC transport also denied).',
    'elapsed_seconds':round(time.time()-start,3),'code_cells_executed':count}
nbformat.validate(nb)
nbformat.write(nb,p)
(root/'audit'/'ml_execution_log.json').write_text(json.dumps({'metadata':dict(nb.metadata.execution_audit),'cells':execution_log},indent=2))
print('Validated and executed',p, 'in',round(time.time()-start,2),'seconds',flush=True)
