import tkinter as tk
from tkinter import ttk, messagebox
from laberinto import Laberinto
from algoritmos import comparar
from reportes import guardar


class Ventana:
    def __init__(self, root):
        self.root = root
        root.title('Robot explorador | Estructura de Datos')
        root.geometry('1060x740')
        root.minsize(840, 620)
        self.mapa, self.resultados, self.tarea = None, [], None
        cab = tk.Frame(root,bg='#293b30',padx=20,pady=12)
        cab.pack(fill='x')
        tk.Label(cab,text='ROBOT EXPLORADOR',bg='#293b30',fg='white',font=('Arial',19,'bold')).pack(anchor='w')
        tk.Label(cab,text='Simulador de laberintos y comparación de estrategias',bg='#293b30',fg='#cdded1').pack(anchor='w')
        controles = ttk.Frame(root,padding=10)
        controles.pack(fill='x')
        self.vars = [tk.StringVar(value=v) for v in ('20','24','','35')]
        for i,(nombre,var) in enumerate(zip(('Filas','Columnas','Semilla opcional','Dificultad'),self.vars)):
            ttk.Label(controles,text=nombre).grid(row=0,column=i,sticky='w',padx=5)
            ttk.Entry(controles,textvariable=var,width=13).grid(row=1,column=i,padx=5)
        ttk.Button(controles,text='Generar',command=self.generar).grid(row=1,column=4,padx=5)
        ttk.Button(controles,text='Comparar',command=self.resolver).grid(row=1,column=5,padx=5)
        cuerpo=ttk.Frame(root,padding=10); cuerpo.pack(fill='both',expand=True)
        cuerpo.columnconfigure(0,weight=3); cuerpo.columnconfigure(1,weight=2); cuerpo.rowconfigure(0,weight=1)
        self.canvas=tk.Canvas(cuerpo,bg='#f4f5f0',highlightthickness=0,width=570,height=500)
        self.canvas.grid(row=0,column=0,sticky='nsew',padx=(0,12)); self.canvas.bind('<Configure>',lambda e:self.dibujar())
        lado=ttk.Frame(cuerpo); lado.grid(row=0,column=1,sticky='nsew')
        ttk.Label(lado,text='Clasificación por pasos',font=('Arial',13,'bold')).pack(anchor='w')
        self.tabla=ttk.Treeview(lado,columns=('nombre','pasos','vistos','ms'),show='headings',height=6,selectmode='browse')
        for k,t,w in zip(('nombre','pasos','vistos','ms'),('Algoritmo','Pasos','Celdas','ms'),(130,55,60,65)):
            self.tabla.heading(k,text=t); self.tabla.column(k,width=w,anchor='center')
        self.tabla.pack(fill='x',pady=7); self.tabla.bind('<<TreeviewSelect>>',self.seleccionar)
        ttk.Button(lado,text='Animar exploración',command=self.animar).pack(fill='x',pady=3)
        ttk.Button(lado,text='Mostrar ruta completa',command=self.seleccionar).pack(fill='x',pady=3)
        self.detalle=tk.Text(lado,wrap='word',height=12,font=('Arial',11)); self.detalle.pack(fill='both',expand=True,pady=7)
        self.estado=tk.StringVar(value=''); ttk.Label(root,textvariable=self.estado,wraplength=900,padding=8).pack(anchor='w')
        self.actual=None; self.cantidad=0; self.generar()
    def cancelar(self):
        if self.tarea is not None:
            self.root.after_cancel(self.tarea); self.tarea=None
    def generar(self):
        try:
            f,c,s,d=[v.get().strip() for v in self.vars]
            nuevo=Laberinto(int(f),int(c),int(s) if s else None,int(d))
        except ValueError as e:
            messagebox.showerror('Datos incorrectos',str(e)); return
        self.cancelar(); self.mapa=nuevo; self.actual=None; self.cantidad=0; self.resultados=[]
        self.tabla.delete(*self.tabla.get_children()); self.detalle.delete('1.0','end')
        self.estado.set(f'Laberinto {nuevo.semilla:08X} | Verde: entrada · Rojo: salida · Azul: ruta · Amarillo: exploración')
        self.dibujar()
    def resolver(self):
        self.cancelar(); self.resultados=comparar(self.mapa)
        self.tabla.delete(*self.tabla.get_children())
        for i,r in enumerate(self.resultados):
            self.tabla.insert('', 'end',iid=str(i),values=(r.nombre,r.pasos,len(r.explorados),f'{r.ms:.3f}'))
        try:
            ruta=guardar(self.mapa,self.resultados)
            self.estado.set(f'Reporte guardado: {ruta.name} | Selecciona una fila para cambiar la ruta.')
        except OSError as e:
            messagebox.showerror('No se pudo guardar el reporte',str(e))
        self.tabla.selection_set('0'); self.seleccionar()
    def seleccionar(self,event=None):
        self.cancelar(); sel=self.tabla.selection()
        if not sel: return
        self.actual=self.resultados[int(sel[0])]; self.cantidad=len(self.actual.explorados)
        self.detalle.delete('1.0','end'); r=self.actual
        self.detalle.insert('end',f'{r.nombre}\nPasos: {r.pasos}\nCeldas exploradas: {len(r.explorados)}\nTiempo: {r.ms:.3f} ms\n\nRuta final (fila, columna):\n'+ ' → '.join(map(str,r.camino)))
        self.dibujar()
    def animar(self):
        if self.actual is None: return
        self.cancelar(); self.cantidad=0; self.avanzar()
    def avanzar(self):
        self.tarea=None; self.cantidad=min(self.cantidad+max(1,len(self.actual.explorados)//100),len(self.actual.explorados)); self.dibujar()
        if self.cantidad<len(self.actual.explorados): self.tarea=self.root.after(25,self.avanzar)
    def dibujar(self):
        if self.mapa is None: return
        cv=self.canvas; cv.delete('all'); m=self.mapa
        ancho,alto=max(cv.winfo_width(),2),max(cv.winfo_height(),2)
        paso=max(1,min((ancho-12)/m.columnas,(alto-12)/m.filas)); x0=(ancho-paso*m.columnas)/2; y0=(alto-paso*m.filas)/2
        vistos=set(self.actual.explorados[:self.cantidad]) if self.actual else set()
        ruta=set(self.actual.camino) if self.actual and self.cantidad==len(self.actual.explorados) else set()
        for f in range(m.filas):
            for c in range(m.columnas):
                p=(f,c); color='#26332e' if not m.libre(p) else '#fbfcf9'
                if p in vistos: color='#e8c77c'
                if p in ruta: color='#3f83b3'
                if p==m.entrada: color='#2d9b64'
                if p==m.salida: color='#c94e48'
                x,y=x0+c*paso,y0+f*paso
                cv.create_rectangle(x,y,x+paso,y+paso,fill=color,outline='#e1e5df' if m.libre(p) else color)
        if self.actual and self.cantidad and self.cantidad<len(self.actual.explorados):
            f,c=self.actual.explorados[self.cantidad-1]; x,y=x0+c*paso,y0+f*paso
            cv.create_oval(x+paso*.2,y+paso*.2,x+paso*.8,y+paso*.8,fill='#a13b88',outline='')


def iniciar():
    root=tk.Tk(); Ventana(root); root.mainloop()
