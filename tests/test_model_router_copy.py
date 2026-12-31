import unittest

from core.model_router import ModelRouter


class ModelRouterCopyTests(unittest.TestCase):
    def test_decision_chain_does_not_mutate_global_routes(self):
        router = ModelRouter()
        try:
            router.decide('private')['chain'].clear()
            self.assertEqual(ModelRouter().chain('private'), ['ollama', 'mock'])
        finally:
            ModelRouter.ROUTES['private'] = ['ollama', 'mock']


if __name__ == '__main__':
    unittest.main()
