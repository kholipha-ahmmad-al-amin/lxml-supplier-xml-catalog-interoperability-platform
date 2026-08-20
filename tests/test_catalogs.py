import unittest
from src.catalogs import SupplierCatalogService,CatalogError
def xml(price='42.50'):return f'<supplierCatalog><supplierId>SUP-265</supplierId><products><product><sku>SKU-265</sku><description>Industrial component</description><price>{price}</price><currency>USD</currency></product></products></supplierCatalog>'
class SupplierCatalogTests(unittest.TestCase):
 def test_submit_review_and_approve_valid_xml_catalog(self):
  app=SupplierCatalogService();app.submit('supplier-integration','CAT-265',xml());app.review('catalog-quality-manager','CAT-265');self.assertEqual(app.approve('catalog-governor','CAT-265').state,'approved')
 def test_schema_security_authorization_conflict_and_missing_controls(self):
  app=SupplierCatalogService()
  with self.assertRaises(CatalogError):app.submit('supplier-owner','CAT-265',xml())
  with self.assertRaises(CatalogError):app.submit('supplier-integration','bad','<broken>')
  with self.assertRaises(CatalogError):app.submit('supplier-integration','CAT-265','<!DOCTYPE x [<!ENTITY a SYSTEM "file:///etc/passwd">]><supplierCatalog/>')
  app.submit('supplier-integration','CAT-265',xml())
  with self.assertRaises(CatalogError):app.submit('supplier-integration','CAT-265',xml())
  with self.assertRaises(CatalogError):app.approve('catalog-governor','CAT-265')
  with self.assertRaises(CatalogError):app.review('catalog-quality-manager','CAT-none')
 def test_nonpositive_price_blocks_review(self):
  app=SupplierCatalogService();app.submit('supplier-integration','CAT-266',xml('0'))
  with self.assertRaises(CatalogError):app.review('catalog-quality-manager','CAT-266')

