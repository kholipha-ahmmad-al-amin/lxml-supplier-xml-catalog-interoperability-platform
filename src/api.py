from flask import Flask,jsonify,request
from .catalogs import SupplierCatalogService,CatalogError
app=Flask(__name__);service=SupplierCatalogService()
def call(fn):
 try:return jsonify(fn())
 except CatalogError as e:return jsonify({'code':e.code,'message':str(e)}),{'FORBIDDEN':403,'VALIDATION':400,'CONFLICT':409,'NOT_FOUND':404}[e.code]
@app.post('/catalogs')
def submit():
 body=request.get_json(force=True);return call(lambda:service.summary(service.submit(request.headers.get('X-Role'),body.get('catalog_id',''),body.get('xml',''))))
@app.post('/catalogs/<id>/review')
def review(id):return call(lambda:service.summary(service.review(request.headers.get('X-Role'),id)))
@app.post('/catalogs/<id>/approve')
def approve(id):return call(lambda:service.summary(service.approve(request.headers.get('X-Role'),id)))
if __name__=='__main__':app.run(host='0.0.0.0',port=15800)
