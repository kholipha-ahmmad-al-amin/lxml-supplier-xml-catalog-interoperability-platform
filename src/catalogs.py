from dataclasses import dataclass,field
from datetime import UTC,datetime
from lxml import etree
class CatalogError(Exception):
 def __init__(self,code,message):super().__init__(message);self.code=code
XSD=b'''<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:element name="supplierCatalog"><xs:complexType><xs:sequence><xs:element name="supplierId" type="supplierIdType"/><xs:element name="products"><xs:complexType><xs:sequence><xs:element name="product" minOccurs="1" maxOccurs="unbounded"><xs:complexType><xs:sequence><xs:element name="sku" type="xs:string"/><xs:element name="description" type="xs:string"/><xs:element name="price" type="xs:decimal"/><xs:element name="currency"><xs:simpleType><xs:restriction base="xs:string"><xs:pattern value="[A-Z]{3}"/></xs:restriction></xs:simpleType></xs:element></xs:sequence></xs:complexType></xs:element></xs:sequence></xs:complexType></xs:element></xs:sequence></xs:complexType></xs:element><xs:simpleType name="supplierIdType"><xs:restriction base="xs:string"><xs:pattern value="SUP-[A-Z0-9-]+"/></xs:restriction></xs:simpleType></xs:schema>'''
@dataclass
class Catalog: catalog_id:str; root:object; state:str='submitted'; audits:list[dict]=field(default_factory=list)
class SupplierCatalogService:
 def __init__(self):self.schema=etree.XMLSchema(etree.fromstring(XSD));self.catalogs={}
 def _audit(self,item,action,role):item.audits.append({'action':action,'role':role,'at':datetime.now(UTC).isoformat()})
 def submit(self,role,catalog_id,xml):
  if role!='supplier-integration':raise CatalogError('FORBIDDEN','supplier-integration role is required')
  if not catalog_id.startswith('CAT-') or not isinstance(xml,str) or '<!DOCTYPE' in xml.upper():raise CatalogError('VALIDATION','catalog identifier and safe XML document are required')
  if catalog_id in self.catalogs:raise CatalogError('CONFLICT','catalog already exists')
  try:root=etree.fromstring(xml.encode(),parser=etree.XMLParser(resolve_entities=False,no_network=True,load_dtd=False));self.schema.assertValid(root)
  except (etree.XMLSyntaxError,etree.DocumentInvalid) as error:raise CatalogError('VALIDATION',str(error))
  item=Catalog(catalog_id,root);self.catalogs[catalog_id]=item;self._audit(item,'catalog.submitted',role);return item
 def review(self,role,catalog_id):
  if role!='catalog-quality-manager':raise CatalogError('FORBIDDEN','catalog-quality-manager role is required')
  item=self._get(catalog_id)
  if item.state!='submitted':raise CatalogError('CONFLICT','only submitted catalog can be reviewed')
  prices=[float(node.text) for node in item.root.xpath('/supplierCatalog/products/product/price')]
  if any(price<=0 for price in prices):raise CatalogError('VALIDATION','catalog product prices must be positive')
  item.state='reviewed';self._audit(item,'catalog.reviewed',role);return item
 def approve(self,role,catalog_id):
  if role!='catalog-governor':raise CatalogError('FORBIDDEN','catalog-governor role is required')
  item=self._get(catalog_id)
  if item.state!='reviewed':raise CatalogError('CONFLICT','only reviewed catalog can be approved')
  item.state='approved';self._audit(item,'catalog.approved',role);return item
 def summary(self,item):return {'catalog_id':item.catalog_id,'state':item.state,'supplier_id':item.root.findtext('supplierId'),'product_count':len(item.root.xpath('/supplierCatalog/products/product')),'audits':item.audits}
 def _get(self,id):
  item=self.catalogs.get(id)
  if not item:raise CatalogError('NOT_FOUND','supplier catalog was not found')
  return item
