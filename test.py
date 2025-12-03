import sys
import os
import unittest

# Adiciona o diretório raiz ao sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importa os casos de teste
from tests.base.Tree.NodeTest import NodeTest

def run_tests():
    """Executa todos os testes da suite"""
    # Cria a suite de testes
    suite = unittest.TestSuite()
    
    # Adiciona os casos de teste
    test_cases = [
        NodeTest,
    ]
    
    for test_case in test_cases:
        suite.addTest(unittest.TestLoader().loadTestsFromTestCase(test_case))
    
    # Executa os testes
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Retorna o resultado
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
