import pandas as pd
import json
import os
from datetime import datetime
from typing import Dict, List

class SistemaVentas:
    def __init__(self):
        # Catálogo de productos
        self.productos = {
            1: {
                "nombre": "Tacos de Arrachera",
                "precio_venta": 65,
                "costo": 45,
                "ganancia": 20
            },
            2: {
                "nombre": "Papas Explosivas",
                "precio_venta": 75,
                "costo": 30,
                "ganancia": 45
            },
            3: {
                "nombre": "Boneless Habaneros con Mango",
                "precio_venta": 120,
                "costo": 45,
                "ganancia": 75
            }
        }
        
        self.archivo_ventas = "ventas_diarias.csv"
        self.archivo_config = "config_sistema.json"
        self.ventas_sesion = []
        
        # Cargar configuración existente
        self.cargar_configuracion()
        
        # Crear archivo de ventas si no existe
        self.inicializar_archivo_ventas()
    
    def cargar_configuracion(self):
        """Carga la configuración del sistema si existe"""
        try:
            if os.path.exists(self.archivo_config):
                with open(self.archivo_config, 'r', encoding='utf-8') as file:
                    config = json.load(file)
                    print("✅ Configuración cargada exitosamente")
            else:
                self.guardar_configuracion()
        except Exception as e:
            print(f"⚠️ Error al cargar configuración: {e}")
            self.guardar_configuracion()
    
    def guardar_configuracion(self):
        """Guarda la configuración del sistema"""
        try:
            config = {
                "productos": self.productos,
                "ultima_actualizacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            with open(self.archivo_config, 'w', encoding='utf-8') as file:
                json.dump(config, file, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Error al guardar configuración: {e}")
    
    def inicializar_archivo_ventas(self):
        """Crea el archivo CSV de ventas si no existe"""
        try:
            if not os.path.exists(self.archivo_ventas):
                df = pd.DataFrame(columns=[
                    'fecha', 'hora', 'producto', 'cantidad', 'precio_unitario', 
                    'costo_unitario', 'total_venta', 'total_costo', 'ganancia'
                ])
                df.to_csv(self.archivo_ventas, index=False)
                print("✅ Archivo de ventas creado exitosamente")
        except Exception as e:
            print(f"❌ Error al inicializar archivo de ventas: {e}")
    
    def mostrar_menu(self):
        """Muestra el menú principal del sistema"""
        print("\n" + "="*50)
        print("🌮 SISTEMA DE VENTAS - NEGOCIO DE TACOS 🌮")
        print("="*50)
        print("1. 📋 Mostrar catálogo de productos")
        print("2. 💰 Registrar venta")
        print("3. 📊 Ver ventas de hoy")
        print("4. 📈 Resumen del día")
        print("5. 📁 Ver historial completo")
        print("6. ⚙️  Administrar productos")
        print("7. 🔄 Exportar datos")
        print("0. 🚪 Salir del sistema")
        print("-" * 50)
    
    def mostrar_catalogo(self):
        """Muestra el catálogo de productos"""
        try:
            print("\n📋 CATÁLOGO DE PRODUCTOS:")
            print("-" * 60)
            for id_producto, info in self.productos.items():
                print(f"{id_producto}. {info['nombre']}")
                print(f"   💵 Precio: ${info['precio_venta']} MXN")
                print(f"   💸 Costo: ${info['costo']} MXN")
                print(f"   💚 Ganancia: ${info['ganancia']} MXN")
                print()
        except Exception as e:
            print(f"❌ Error al mostrar catálogo: {e}")
    
    def registrar_venta(self):
        """Registra una nueva venta"""
        try:
            self.mostrar_catalogo()
            
            # Seleccionar producto
            while True:
                try:
                    id_producto = int(input("🛒 Selecciona el producto (número): "))
                    if id_producto in self.productos:
                        break
                    else:
                        print("❌ Producto no válido. Intenta nuevamente.")
                except ValueError:
                    print("❌ Por favor ingresa un número válido.")
            
            # Ingresar cantidad
            while True:
                try:
                    cantidad = int(input("📦 Cantidad a vender: "))
                    if cantidad > 0:
                        break
                    else:
                        print("❌ La cantidad debe ser mayor a 0.")
                except ValueError:
                    print("❌ Por favor ingresa un número válido.")
            
            # Calcular totales
            producto = self.productos[id_producto]
            total_venta = cantidad * producto['precio_venta']
            total_costo = cantidad * producto['costo']
            ganancia = total_venta - total_costo
            
            # Crear registro de venta
            venta = {
                'fecha': datetime.now().strftime("%Y-%m-%d"),
                'hora': datetime.now().strftime("%H:%M:%S"),
                'producto': producto['nombre'],
                'cantidad': cantidad,
                'precio_unitario': producto['precio_venta'],
                'costo_unitario': producto['costo'],
                'total_venta': total_venta,
                'total_costo': total_costo,
                'ganancia': ganancia
            }
            
            # Guardar en archivo
            df = pd.DataFrame([venta])
            if os.path.exists(self.archivo_ventas) and os.path.getsize(self.archivo_ventas) > 0:
                df.to_csv(self.archivo_ventas, mode='a', header=False, index=False)
            else:
                df.to_csv(self.archivo_ventas, index=False)
            
            # Agregar a ventas de sesión
            self.ventas_sesion.append(venta)
            
            # Mostrar confirmación
            print("\n✅ VENTA REGISTRADA EXITOSAMENTE")
            print(f"🍽️  Producto: {producto['nombre']}")
            print(f"📦 Cantidad: {cantidad}")
            print(f"💰 Total: ${total_venta} MXN")
            print(f"💚 Ganancia: ${ganancia} MXN")
            
        except Exception as e:
            print(f"❌ Error al registrar venta: {e}")
    
    def ver_ventas_hoy(self):
        """Muestra las ventas del día actual"""
        try:
            if not os.path.exists(self.archivo_ventas):
                print("📝 No hay ventas registradas aún.")
                return
            
            df = pd.read_csv(self.archivo_ventas)
            fecha_hoy = datetime.now().strftime("%Y-%m-%d")
            ventas_hoy = df[df['fecha'] == fecha_hoy]
            
            if ventas_hoy.empty:
                print("📝 No hay ventas registradas para hoy.")
                return
            
            print(f"\n📊 VENTAS DEL DÍA: {fecha_hoy}")
            print("-" * 80)
            
            for _, venta in ventas_hoy.iterrows():
                print(f"🕐 {venta['hora']} - {venta['producto']}")
                print(f"   📦 Cantidad: {venta['cantidad']} | 💰 Total: ${venta['total_venta']} MXN | 💚 Ganancia: ${venta['ganancia']} MXN")
                print()
            
        except Exception as e:
            print(f"❌ Error al mostrar ventas de hoy: {e}")
    
    def resumen_dia(self):
        """Muestra un resumen financiero del día"""
        try:
            if not os.path.exists(self.archivo_ventas):
                print("📝 No hay ventas registradas aún.")
                return
            
            df = pd.read_csv(self.archivo_ventas)
            fecha_hoy = datetime.now().strftime("%Y-%m-%d")
            ventas_hoy = df[df['fecha'] == fecha_hoy]
            
            if ventas_hoy.empty:
                print("📝 No hay ventas registradas para hoy.")
                return
            
            # Calcular totales
            total_ventas = ventas_hoy['total_venta'].sum()
            total_costos = ventas_hoy['total_costo'].sum()
            ganancia_total = ventas_hoy['ganancia'].sum()
            total_productos = ventas_hoy['cantidad'].sum()
            margen = (ganancia_total / total_ventas * 100) if total_ventas > 0 else 0
            
            print(f"\n📈 RESUMEN DEL DÍA: {fecha_hoy}")
            print("=" * 50)
            print(f"🍽️  Total productos vendidos: {total_productos}")
            print(f"💰 Ingresos brutos: ${total_ventas:,.2f} MXN")
            print(f"💸 Costos totales: ${total_costos:,.2f} MXN")
            print(f"💚 Ganancia neta: ${ganancia_total:,.2f} MXN")
            print(f"📊 Margen de ganancia: {margen:.1f}%")
            
            # Producto más vendido
            producto_top = ventas_hoy.groupby('producto')['cantidad'].sum().idxmax()
            cantidad_top = ventas_hoy.groupby('producto')['cantidad'].sum().max()
            print(f"🏆 Producto más vendido: {producto_top} ({cantidad_top} unidades)")
            
        except Exception as e:
            print(f"❌ Error al generar resumen del día: {e}")
    
    def ver_historial(self):
        """Muestra el historial completo de ventas"""
        try:
            if not os.path.exists(self.archivo_ventas):
                print("📝 No hay ventas registradas aún.")
                return
            
            df = pd.read_csv(self.archivo_ventas)
            
            if df.empty:
                print("📝 No hay ventas registradas aún.")
                return
            
            print("\n📁 HISTORIAL COMPLETO DE VENTAS")
            print("-" * 50)
            print(f"📊 Total de registros: {len(df)}")
            print(f"💰 Ingresos totales: ${df['total_venta'].sum():,.2f} MXN")
            print(f"💚 Ganancia total: ${df['ganancia'].sum():,.2f} MXN")
            
            # Mostrar últimas 10 ventas
            print("\n🕐 ÚLTIMAS 10 VENTAS:")
            print("-" * 50)
            ultimas = df.tail(10)
            for _, venta in ultimas.iterrows():
                print(f"{venta['fecha']} {venta['hora']} - {venta['producto']} x{venta['cantidad']} = ${venta['total_venta']} MXN")
            
        except Exception as e:
            print(f"❌ Error al mostrar historial: {e}")
    
    def exportar_datos(self):
        """Exporta los datos a diferentes formatos"""
        try:
            if not os.path.exists(self.archivo_ventas):
                print("📝 No hay datos para exportar.")
                return
            
            df = pd.read_csv(self.archivo_ventas)
            fecha_actual = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Exportar a Excel
            archivo_excel = f"ventas_backup_{fecha_actual}.xlsx"
            df.to_excel(archivo_excel, index=False)
            
            # Crear resumen
            resumen = df.groupby('fecha').agg({
                'cantidad': 'sum',
                'total_venta': 'sum',
                'ganancia': 'sum'
            }).reset_index()
            
            with pd.ExcelWriter(archivo_excel, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name='Ventas_Detalladas', index=False)
                resumen.to_excel(writer, sheet_name='Resumen_Diario', index=False)
            
            print(f"✅ Datos exportados exitosamente a: {archivo_excel}")
            
        except Exception as e:
            print(f"❌ Error al exportar datos: {e}")
    
    def ejecutar(self):
        """Función principal que ejecuta el sistema"""
        print("🌮 ¡Bienvenido al Sistema de Ventas de Tacos! 🌮")
        
        while True:
            try:
                self.mostrar_menu()
                opcion = input("👉 Selecciona una opción: ").strip()
                
                if opcion == "1":
                    self.mostrar_catalogo()
                elif opcion == "2":
                    self.registrar_venta()
                elif opcion == "3":
                    self.ver_ventas_hoy()
                elif opcion == "4":
                    self.resumen_dia()
                elif opcion == "5":
                    self.ver_historial()
                elif opcion == "6":
                    print("⚙️ Función de administrar productos en desarrollo...")
                elif opcion == "7":
                    self.exportar_datos()
                elif opcion == "0":
                    print("\n👋 ¡Gracias por usar el Sistema de Ventas!")
                    print("💚 ¡Que tengas muchas ventas exitosas!")
                    break
                else:
                    print("❌ Opción no válida. Intenta nuevamente.")
                
                input("\n⏸️  Presiona Enter para continuar...")
                
            except KeyboardInterrupt:
                print("\n\n👋 Sistema cerrado por el usuario.")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")
                print("🔄 El sistema continuará funcionando...")
                input("⏸️  Presiona Enter para continuar...")

# Ejecutar el sistema
if __name__ == "__main__":
    sistema = SistemaVentas()
    sistema.ejecutar()
