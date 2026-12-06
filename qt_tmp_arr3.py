exec(open('qt_tmp_arr.py').read().split("jobs =")[0])
import numpy as np
x0 = 64.95 + n*dx*3
parts=[]
for h in range(2):
    y0 = 37.3 - h*n*dx
    for t in range(5):
        try:
            req = dict(expression=br, fileFormat='NPY', grid=dict(dimensions=dict(width=n,height=n),
               affineTransform=dict(scaleX=dx,shearX=0,translateX=x0,shearY=0,scaleY=-dx,translateY=y0), crsCode='EPSG:4326'))
            a = np.load(io.BytesIO(ee.data.computePixels(req))); a = a['br'] if a.dtype.names else a
            parts.append(np.asarray(a,dtype=np.float32)); print('part',h,a.shape,flush=True); break
        except Exception as e:
            print('retry',h,str(e)[:80],flush=True); time.sleep(8)
np.save('/workspace/qt_tmp/br25_3_0.npy', np.vstack(parts)); print('saved')
