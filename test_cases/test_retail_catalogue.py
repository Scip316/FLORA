"""Synthetic catalogue/identity checks; fixtures are not product observations."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "EDA/scripts"))
sys.path.insert(0, str(ROOT / "downloads/sources"))
import notebook_support
import acquire_preharvest
import acquire_retail_catalogue

catalogue = notebook_support.load_module("retail_catalogue")


def source_fixture(sku="1", role="fruit"):
    name = "Sample Banana" if role == "fruit" else "Sample Garden Product"
    category = {"name": "Fruits" if role == "fruit" else "Gardening", "parentCategory": None}
    metadata = {"DisplayUnit": "1 per pack", "Weight": "1 gm", "Country of Origin": "source country",
                "Dietary Attributes": [], "Ingredients": None, "Storage Information": "keep cool"}
    entity = {"clientItemId": sku, "name": name, "primaryCategory": category, "metaData": metadata,
              "barcodes": ["1234567890123"], "brand": {"name": "Sample"}, "status": "ENABLED"}
    payload = {"props": {"pageProps": {"product": {"code": 200, "status": "SUCCESS", "data": {"page": {"entity": entity}}}}}}
    plan = {"asset_id": "SNAPSHOT", "product_id": "FP_"+sku, "role": role,
            "expected_name_fragment": "Sample", "crop_group": "banana" if role == "fruit" else "",
            "variety_label": "", "url": "https://example.com/product/"+sku}
    return payload, plan


def html(payload):
    return '<html><script id="__NEXT_DATA__" type="application/json">'+json.dumps(payload)+'</script></html>'


def products_fixture():
    rows = []
    for sku, role in [("1", "fruit"), ("2", "fruit"), ("3", "growing_input")]:
        payload, plan = source_fixture(sku, role)
        row, _ = catalogue.parse_fairprice(html(payload), plan)
        rows.append(row)
    return catalogue.pd.DataFrame(rows)


class RetailCatalogueTests(unittest.TestCase):
    def test_missing_ingredients_and_metadata_weight_are_not_invented_composition(self):
        payload, plan = source_fixture()
        product, claims = catalogue.parse_fairprice(html(payload), plan)
        self.assertEqual(product["ingredients_original"], "")
        self.assertEqual(product["ingredient_field_status"], "not_provided_unknown")
        self.assertEqual(product["pack_original"], "1 per pack")
        self.assertEqual(product["metadata_weight_original"], "1 gm")
        self.assertEqual(product["cultivation_history_status"], "not_provided_unknown")
        self.assertEqual(claims[0]["scenario_role"], "postharvest_background")

    def test_numeric_route_without_product_and_duplicate_embedded_records_fail(self):
        _, plan = source_fixture()
        with self.assertRaisesRegex(ValueError, "no product record"):
            catalogue.parse_fairprice(html({"props": {"pageProps": {}}}), plan)
        payload, plan = source_fixture()
        with self.assertRaisesRegex(ValueError, "one verified"):
            catalogue.parse_fairprice(html(payload)+html(payload), plan)

    def test_exact_sku_and_category_required_not_just_fruit_in_name(self):
        payload, plan = source_fixture()
        plan["product_id"] = "FP_9"
        with self.assertRaisesRegex(ValueError, "SKU differs"):
            catalogue.parse_fairprice(html(payload), plan)
        plan["product_id"] = "FP_1"
        payload["props"]["pageProps"]["product"]["data"]["page"]["entity"]["primaryCategory"]["name"] = "Baby Food"
        with self.assertRaisesRegex(ValueError, "fruit category"):
            catalogue.parse_fairprice(html(payload), plan)

    def test_variety_and_ingredient_schema_are_not_guessed(self):
        payload, plan = source_fixture()
        plan["variety_label"] = "Cavendish"
        with self.assertRaisesRegex(ValueError, "Variety not supported"):
            catalogue.parse_fairprice(html(payload), plan)
        plan["variety_label"] = ""
        payload["props"]["pageProps"]["product"]["data"]["page"]["entity"]["metaData"]["Ingredients"] = {"unknown": "format"}
        with self.assertRaisesRegex(ValueError, "ingredient field schema"):
            catalogue.parse_fairprice(html(payload), plan)

    def test_retail_health_language_remains_a_source_claim(self):
        payload, plan = source_fixture()
        entity = payload["props"]["pageProps"]["product"]["data"]["page"]["entity"]
        entity["metaData"]["Key Information"] = "seller claims improved health"
        _, claims = catalogue.parse_fairprice(html(payload), plan)
        self.assertTrue(all(c["evidence_type"] == "retailer_listing_statement" for c in claims))

    def test_manufacturer_nested_description_and_exact_sku_extracted(self):
        text = '<html><span class="sku">1234567890123</span><div id="tab-description"><p>Active: <b>sample</b></p><div>nested text</div>end</div><p>outside</p></html>'
        record = catalogue.parse_manufacturer(text, "MF")
        self.assertEqual(record["manufacturer_gtin"], "1234567890123")
        self.assertIn("nested text end", record["description_original"])
        self.assertNotIn("outside", record["description_original"])

    def test_same_name_different_barcode_cannot_borrow_manufacturer_ingredient(self):
        products = products_fixture()
        record = {"declaration_id": "R1", "product_id": "FP_3", "source_kind": "manufacturer",
                  "source_asset_id": "MF", "source_gtin": "9999999999999", "source_quote": "MALDISON",
                  "chemical_original": "MALDISON", "casrn": "121-75-5", "identity_status": "exact_synonym_corroborated"}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"declarations.csv";catalogue.pd.DataFrame([record]).to_csv(path,index=False)
            with patch.object(catalogue,"DECLARATIONS",path),patch.object(catalogue,"identity_aliases",return_value={"maldison"}):
                with self.assertRaisesRegex(ValueError,"exact retail barcode"):
                    catalogue.validate_declarations(products,{"MF":{"manufacturer_gtin":"9999999999999","description_original":"MALDISON"}})

    def test_fruit_comparison_refuses_duplicates_wrong_roles_and_health_inference(self):
        products = products_fixture()
        result = catalogue.compare_fruits(products,["FP_1","FP_2"])
        self.assertEqual(result["health_risk_comparison"],"unknown")
        self.assertEqual(result["application_history_comparison"],"unknown")
        for identifiers in [["FP_1","FP_1"],["FP_1","FP_3"],["FP_1","FP_missing"]]:
            with self.assertRaises(ValueError):catalogue.compare_fruits(products,identifiers)

    def test_search_is_discovery_and_selection_remains_exact(self):
        products = products_fixture()
        self.assertEqual(len(catalogue.search_products(products,"banana","fruit")),2)
        self.assertTrue(catalogue.search_products(products,"[.*]").empty)
        with self.assertRaisesRegex(ValueError,"exact product ID"):
            catalogue.select_product(products,"Sample Banana")

    def test_product_chemical_link_does_not_become_crop_exposure_or_human_risk(self):
        products=products_fixture()
        declarations=catalogue.pd.DataFrame([{"product_id":"FP_3","casrn":"121-75-5","amount_original":"500","unit_original":"g/L"}])
        claims=catalogue.pd.DataFrame([{"product_id":"FP_3","text":"synthetic seller claim"}])
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"health.csv"
            catalogue.pd.DataFrame([{"chemical_casrn":"121-75-5;1634-78-2","finding":"synthetic mechanism fixture"}]).to_csv(path,index=False)
            with patch.object(catalogue,"HEALTH_EVIDENCE",path):
                result=catalogue.trace_product(products,claims,declarations,"FP_3","FP_1")
        self.assertEqual(result["chemical_CAS_links"],["121-75-5"])
        self.assertEqual(len(result["chemical_evidence"]),1)
        self.assertEqual(result["measured_plant_health_effect"],"unknown")
        self.assertEqual(result["harvest_residue"],"unknown")
        self.assertEqual(result["chain_status"],"incomplete_evidence")
        self.assertIsNone(result["human_risk_level"])

    def test_extra_validation_rejects_bad_snapshot_before_publication(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder);raw=root/"raw"
            row={"asset_id":"BAD","source_id":"TEST","file_name":"page.html","url":"https://example.com/page","landing_url":"","kind":"html"}
            class Response:
                headers={}
                def __enter__(self):return self
                def __exit__(self,*args):return False
                def read(self,size):
                    if hasattr(self,"read_done"):return b""
                    self.read_done=True;return b"<html>wrong item</html>"
            def invalid(content,plan):raise ValueError("wrong item")
            with patch.object(acquire_preharvest,"ROOT",root),patch.object(acquire_preharvest.shared,"RAW",raw),patch.object(acquire_preharvest.urllib.request,"urlopen",return_value=Response()):
                result=acquire_preharvest.acquire_one(row,{},raw,invalid)
            self.assertEqual(result["status"],"failed")
            self.assertFalse((raw/"BAD/page.html").exists())


if __name__ == "__main__":
    unittest.main()
