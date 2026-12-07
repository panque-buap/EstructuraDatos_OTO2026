import tempfile
import unittest
from laberinto import Laberinto
from algoritmos import comparar, BFS, DFS, DFSRecursivo, AEstrella
from estructuras import Pila, Cola, ColaPrioridad
from reportes import guardar


class Pruebas(unittest.TestCase):
    def test_pila(self):
        p=Pila(); p.agregar(1); p.agregar(2); self.assertEqual(p.sacar(),2); self.assertEqual(p.cima(),1)
    def test_cola(self):
        c=Cola(); c.agregar(1); c.agregar(2); self.assertEqual(c.sacar(),1); self.assertEqual(c.sacar(),2); self.assertFalse(c)
    def test_prioridad(self):
        q=ColaPrioridad()
        for p,x in [(5,'a'),(2,'b'),(2,'c'),(1,'d')]: q.agregar(p,x)
        self.assertEqual([q.sacar() for _ in range(4)],['d','b','c','a'])
    def test_rangos(self):
        for f,c,d in [(9,10,30),(10,51,30),(10,10,80)]:
            with self.assertRaises(ValueError): Laberinto(f,c,1,d)
    def test_semilla(self):
        self.assertEqual(Laberinto(20,24,42).texto(),Laberinto(20,24,42).texto())
        self.assertNotEqual(Laberinto(20,24,42).texto(),Laberinto(20,24,43).texto())
    def test_caminos(self):
        for f,c in [(10,10),(11,12),(12,11),(50,50)]:
            for semilla in range(8):
                m=Laberinto(f,c,semilla,65)
                for r in comparar(m):
                    self.assertEqual(r.camino[0],m.entrada); self.assertEqual(r.camino[-1],m.salida)
                    self.assertTrue(all(m.libre(p) for p in r.camino))
                    self.assertTrue(all(b in list(m.vecinos(a)) for a,b in zip(r.camino,r.camino[1:])))
                    self.assertEqual(len(r.explorados),len(set(r.explorados)))
    def test_optimo(self):
        for s in range(20):
            m=Laberinto(25,26,s)
            self.assertEqual(BFS().ejecutar(m).pasos,AEstrella().ejecutar(m).pasos)
    def test_dfs(self):
        for s in range(12):
            m=Laberinto(50,50,s,65); a,b=DFS().ejecutar(m),DFSRecursivo().ejecutar(m)
            self.assertEqual(a.camino,b.camino); self.assertEqual(a.explorados,b.explorados)
    def test_orden(self):
        r=comparar(Laberinto(20,24,42)); claves=[(x.pasos,len(x.explorados)) for x in r]
        self.assertEqual(claves,sorted(claves))
    def test_reporte(self):
        m=Laberinto(10,10,42)
        with tempfile.TemporaryDirectory() as tmp:
            p=guardar(m,comparar(m),tmp); txt=p.read_text(encoding='utf-8')
            for s in ('0000002A','BFS','A*','DFS recursivo','Greedy','Ruta final'): self.assertIn(s,txt)


if __name__=='__main__': unittest.main()
