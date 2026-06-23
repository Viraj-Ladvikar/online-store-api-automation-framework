import pytest
import requests
import json
from routes.Routes import Routes
from payloads.Payload import Payload

class TestProductAPI:
    @pytest.fixture(autouse=True)
    def init_class_vars(self,setup):
        self.base_url = setup['base_url']
        self.config = setup['config']
        self.category = 'electronics'
        self.payload = Payload().product_payload()

    @pytest.mark.order(1)
    @pytest.mark.smoke
    def test_get_all_products(self):
        response = requests.get(self.base_url+Routes.GET_ALL_PRODUCTS)
        assert response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))
        assert len(data)>0

    @pytest.mark.order(2)
    @pytest.mark.sanity
    def test_get_single_product_by_id(self):
        product_id = self.config.get_property('productId')
        endpoint = self.base_url+Routes.GET_PRODUCTS_BY_ID.format(id=product_id)
        response = requests.get(endpoint)
        assert response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))

    @pytest.mark.order(3)
    @pytest.mark.smoke
    def test_get_product_by_limit(self):
        endpoint = self.base_url+Routes.GET_PRODUCTS_WITH_LIMIT.format(limit=4)
        response = requests.get(endpoint)
        assert response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))

    @pytest.mark.order(4)
    @pytest.mark.sanity
    def test_get_sorted_product(self):
        endpoint = self.base_url+Routes.GET_PRODUCTS_SORTED.format(order ="desc")
        response = requests.get(endpoint)
        assert response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))

    @pytest.mark.order(5)
    @pytest.mark.smoke
    def test_get_all_categories(self):
        endpoint = self.base_url+Routes.GET_ALL_CATEGORIES
        response = requests.get(endpoint)
        assert  response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))

    @pytest.mark.order(6)
    def test_get_product_by_category(self):
        endpoint = self.base_url+Routes.GET_PRODUCTS_BY_CATEGORY.format(category=self.category)
        response = requests.get(endpoint)
        assert response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))

    @pytest.mark.order(7)
    @pytest.mark.regression
    @pytest.mark.dependency(name='add_product')
    def test_add_new_product(self):
        endpoint = self.base_url+Routes.CREATE_PRODUCT
        response = requests.post(endpoint,json = self.payload.__dict__)
        assert response.status_code == 201
        data = response.json()
        assert data['title'] == self.payload.__dict__['title']
        # print(json.dumps(data, indent=4))
        product_id = data['id']

    @pytest.mark.order(8)
    @pytest.mark.regression
    @pytest.mark.dependency(depends=["add_product"])
    def test_update_product(self):

        endpoint = self.base_url+Routes.UPDATE_PRODUCT.format(id =self.config.get_property('productId'))
        response = requests.put(endpoint,json = self.payload.__dict__)
        assert response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))

    @pytest.mark.order(9)
    @pytest.mark.regression
    @pytest.mark.dependency(depends=["add_product"])
    def test_delete_product(self):
        endpoint = self.base_url+Routes.DELETE_PRODUCT.format(id = self.config.get_property('productId'))
        response = requests.delete(endpoint)
        assert response.status_code == 200
        data = response.json()
        # print(json.dumps(data, indent=4))
