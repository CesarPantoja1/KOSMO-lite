# 5    ANEXOS

| Anexo | Ancla |
|---|---|
| [Anexo I. Arquitectura de directorios, entidades y mapeo de rutas](#anexo-i) | `#anexo-i` |
| [Anexo II. Catálogo de operaciones REST y estructura de eventos SSE](#anexo-ii) | `#anexo-ii` |
| [Anexo III. Configuración y evidencia de pruebas automatizadas](#anexo-iii) | `#anexo-iii` |
| [Anexo IV. Capturas de pantalla de la interfaz de KOSMO Lite](#anexo-iv) | `#anexo-iv` |
| [Anexo V. Fragmentos de estado y validación](#anexo-v) | `#anexo-v` |

---

<a id="anexo-i"></a>

## Anexo I. Arquitectura de directorios, entidades y mapeo de rutas

<a id="i-1"></a>

### I.1 Árbol de directorios completo

```text
app/
├── (app)/
│   ├── crear-proyecto/
│   │   └── page.tsx
│   ├── onboarding/
│   │   └── page.tsx
│   ├── perfil/
│   │   └── page.tsx
│   ├── proyecto/
│   │   ├── [fase]/
│   │   │   └── consistencia/
│   │   │       └── page.tsx
│   │   ├── caracteristicas/
│   │   │   ├── nueva/
│   │   │   │   └── page.tsx
│   │   │   └── page.tsx
│   │   ├── codigo/
│   │   │   ├── resumen/
│   │   │   │   └── page.tsx
│   │   │   └── page.tsx
│   │   ├── descubrimiento/
│   │   │   └── page.tsx
│   │   ├── requisitos/
│   │   │   └── page.tsx
│   │   └── page.tsx
│   └── layout.tsx
├── (root)/
│   └── layout.tsx
├── globals.css
├── kosmo.png
├── layout.tsx
├── not-found.tsx
├── page.tsx
└── session-expired-listener.tsx

src/
├── entities/
│   ├── ai-config/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── characteristic/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── chat/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── consistency/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── deploy/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── discovery/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── implementation/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── integration/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── project/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   ├── requirements/
│   │   ├── api/
│   │   ├── model/
│   │   └── index.ts
│   └── user/
│       ├── api/
│       └── index.ts
├── features/
│   ├── ai-config/
│   │   ├── ui/
│   │   └── index.ts
│   ├── app-state/
│   │   ├── lib/
│   │   ├── model/
│   │   └── index.ts
│   ├── aside-characteristic/
│   │   ├── ui/
│   │   └── index.ts
│   ├── chatbot/
│   │   ├── model/
│   │   ├── ui/
│   │   └── index.ts
│   ├── github-sync/
│   │   ├── model/
│   │   ├── ui/
│   │   └── index.ts
│   ├── initialize/
│   │   ├── model/
│   │   └── index.ts
│   └── markdown-editor/
│       ├── lib/
│       ├── model/
│       ├── ui/
│       └── index.ts
├── pages/
│   ├── HomePage/
│   │   ├── ui/
│   │   └── index.ts
│   ├── Onboarding/
│   │   ├── model/
│   │   ├── ui/
│   │   └── index.ts
│   ├── ProfilePage/
│   │   ├── ui/
│   │   └── index.ts
│   ├── project/
│   │   ├── CharacteristicsPage/
│   │   ├── ConsistencyPage/
│   │   ├── CreateProjectPage/
│   │   ├── DiscoveryPage/
│   │   ├── ImplementationPage/
│   │   └── RequirementsPage/
│   └── RootPage/
│       ├── ui/
│       └── index.ts
├── shared/
│   ├── api/
│   │   ├── auth.ts
│   │   ├── client.ts
│   │   ├── config.ts
│   │   ├── errors.ts
│   │   ├── headers.ts
│   │   └── index.ts
│   ├── lib/
│   │   ├── index.ts
│   │   ├── pkce.ts
│   │   ├── session-events.ts
│   │   ├── sse.ts
│   │   └── zod.ts
│   ├── model/
│   │   ├── auth-store.ts
│   │   ├── auth-types.ts
│   │   ├── chat-message.ts
│   │   └── index.ts
│   └── ui/
│       ├── icons/
│       ├── toast/
│       ├── AuthGuard.tsx
│       ├── CharacterCounter.tsx
│       ├── index.ts
│       ├── Loading.tsx
│       ├── markdown-text.tsx
│       ├── ModalConfirm.tsx
│       └── OAuthIntegration.tsx
├── test/
│   ├── mocks/
│   │   └── next-navigation.ts
│   ├── msw/
│   │   ├── handlers.ts
│   │   ├── server.ts
│   │   └── sse.ts
│   ├── factories.ts
│   ├── index.ts
│   ├── render.tsx
│   └── vitest.d.ts
└── widgets/
    ├── gestion-repositorio-github/
    │   ├── lib/
    │   ├── ui/
    │   └── index.ts
    ├── main-navbar/
    │   ├── model/
    │   ├── ui/
    │   └── index.tsx
    ├── root-navbar/
    │   ├── ui/
    │   └── index.ts
    └── wizard-navegacion/
        ├── model/
        ├── ui/
        └── index.ts
```

<a id="i-2"></a>

### I.2 Catálogo de las 11 entidades (src/entities)

<a id="tabla-5-1"></a>

**Tabla 5.1.** Catálogo de entidades

| # | Slice | Segmentos | Responsabilidad | Store Zustand | Persistencia localStorage |
|---|---|---|---|---|---|
| 1 | `ai-config` | api, model | Proveedor, modelo y clave de IA del usuario | `useAiConfigStore` | No |
| 2 | `characteristic` | api, model | Características del proyecto, selección y chat asociado | `useCharacteristicStore` | Sí (`kosmo-characteristic-store`) |
| 3 | `chat` | api, model | Sesiones de chat y cliente de streaming SSE | `useChatSessionsStore` | No |
| 4 | `consistency` | api, model | Estado/revisión de consistencia entre fases; bloqueo de navegación | `useConsistencyGateStore` | No |
| 5 | `deploy` | api, model | Despliegue en Railway | — | No |
| 6 | `discovery` | api, model | Documento de descubrimiento e historial de chat | `useDiscoveryStore` | Sí (`kosmo-discovery-store`) |
| 7 | `implementation` | api, model | Generación de código, árbol de archivos y eventos de progreso | `useImplementationStore` | Sí (`kosmo-implementation-store`) |
| 8 | `integration` | api, model | Integraciones OAuth (GitHub, Railway) | — | No |
| 9 | `project` | api, model | Proyecto actual, listado y estado de GitHub | `useProjectStore` | Sí (`kosmo-project-store`) |
| 10 | `requirements` | api, model | Requisitos EARS por característica | `useRequirementsStore` | Sí (`kosmo-requirements-store`) |
| 11 | `user` | api | Usuario autenticado (`GET /auth/me`) | usa `shared/model/auth-store` | Sí vía `kosmo-auth-store` (en `shared`) |

<a id="i-3"></a>

### I.3 Mapeo de las 12 rutas de App Router

<a id="tabla-5-2"></a>

**Tabla 5.2.** Mapeo de rutas de Kosmo Lite

| # | Grupo de ruta | URL | Archivo page.tsx |
|---|---|---|---|
| 1 | (root) | `/` | `app/page.tsx` |
| 2 | `(app)` | `/onboarding` | `app/(app)/onboarding/page.tsx` |
| 3 | `(app)` | `/perfil` | `app/(app)/perfil/page.tsx` |
| 4 | `(app)` | `/crear-proyecto` | `app/(app)/crear-proyecto/page.tsx` |
| 5 | `(app)` | `/proyecto` | `app/(app)/proyecto/page.tsx` |
| 6 | `(app)` | `/proyecto/descubrimiento` | `app/(app)/proyecto/descubrimiento/page.tsx` |
| 7 | `(app)` | `/proyecto/caracteristicas` | `app/(app)/proyecto/caracteristicas/page.tsx` |
| 8 | `(app)` | `/proyecto/caracteristicas/nueva` | `app/(app)/proyecto/caracteristicas/nueva/page.tsx` |
| 9 | `(app)` | `/proyecto/requisitos` | `app/(app)/proyecto/requisitos/page.tsx` |
| 10 | `(app)` | `/proyecto/[fase]/consistencia` | `app/(app)/proyecto/[fase]/consistencia/page.tsx` |
| 11 | `(app)` | `/proyecto/codigo` | `app/(app)/proyecto/codigo/page.tsx` |
| 12 | `(app)` | `/proyecto/codigo/resumen` | `app/(app)/proyecto/codigo/resumen/page.tsx` |

---

<a id="anexo-ii"></a>

## Anexo II. Catálogo de operaciones REST y estructura de eventos SSE

<a id="ii-1"></a>

### II.1 Operaciones REST por entidad (50)

<a id="tabla-5-3"></a>

**Tabla 5.3.** Operaciones HTTP de Entidades

| # | Entidad | Método | Endpoint | Propósito |
|---|---|---|---|---|
| 1 | ai-config | GET | `/ai-config/providers` | Listar proveedores de IA disponibles |
| 2 | ai-config | GET | `/ai-config` | Obtener la configuración de IA del usuario |
| 3 | ai-config | POST | `/ai-config` | Guardar proveedor, modelo y clave de API |
| 4 | ai-config | DELETE | `/ai-config` | Eliminar la configuración de IA |
| 5 | ai-config | POST | `/ai-config/test` | Probar la conexión con el proveedor |
| 6 | characteristic | GET | `/projects/{projectId}/features` | Listar características del proyecto |
| 7 | characteristic | POST | `/projects/{projectId}/features` | Generar características con IA |
| 8 | characteristic | POST | `/projects/{projectId}/features/suggest` | Sugerir características adicionales |
| 9 | characteristic | POST | `/projects/{projectId}/features/manual` | Crear una característica manualmente |
| 10 | characteristic | GET | `/features/{featureId}/chat/history` | Historial del chat de una característica |
| 11 | characteristic | DELETE | `/projects/{projectId}/features/{featureId}` | Eliminar una característica |
| 12 | chat | GET | `/projects/{projectId}/chat-sessions` | Listar sesiones de chat del proyecto |
| 13 | chat | POST | `/projects/{projectId}/chat-sessions` | Crear una sesión de chat |
| 14 | chat | DELETE | `/projects/{projectId}/chat-sessions/{sessionId}` | Eliminar una sesión de chat |
| 15 | consistency | GET | `/projects/{projectId}/consistency/status` | Estado de consistencia entre fases |
| 16 | consistency | GET | `/projects/{projectId}/consistency/review?target_phase=` | Reporte de revisión de una fase |
| 17 | consistency | POST | `/projects/{projectId}/consistency/evaluations/{evaluationId}/apply` | Aplicar una corrección sugerida |
| 18 | consistency | POST | `/projects/{projectId}/consistency/evaluations/{evaluationId}/discard` | Descartar una evaluación |
| 19 | consistency | POST | `/projects/{projectId}/consistency/review/bulk` | Resolver evaluaciones en lote |
| 20 | consistency | GET | `/projects/{projectId}/consistency/activity?limit=` | Actividad reciente de consistencia |
| 21 | deploy | GET | `/projects/{projectId}/deploy` | Estado del despliegue |
| 22 | deploy | POST | `/projects/{projectId}/deploy/railway` | Iniciar despliegue en Railway |
| 23 | deploy | DELETE | `/projects/{projectId}/deploy` | Eliminar el despliegue |
| 24 | discovery | GET | `/projects/{projectId}/discovery` | Obtener el documento de descubrimiento |
| 25 | discovery | PUT | `/projects/{projectId}/discovery` | Guardar el descubrimiento (autoguardado) |
| 26 | discovery | POST | `/projects/{projectId}/discovery` | Generar el descubrimiento con IA |
| 27 | discovery | GET | `/projects/{projectId}/discovery/chat` | Historial del chat de descubrimiento |
| 28 | implementation | GET | `/implementations?feature_id=` | Consultar la implementación de una característica |
| 29 | implementation | POST | `/implementations` | Iniciar la generación de código |
| 30 | implementation | GET | `/implementations/{implementationId}/files/content?path=` | Contenido de un archivo generado |
| 31 | integration | GET | `/integrations/{provider}/status` | Estado de integración (GitHub, Railway) |
| 32 | integration | POST | `/integrations/{provider}/connect` | Conectar un proveedor |
| 33 | integration | DELETE | `/integrations/{provider}` | Desconectar un proveedor |
| 34 | project | GET | `/projects` | Listar proyectos |
| 35 | project | GET | `/projects/{id}` | Obtener un proyecto |
| 36 | project | POST | `/projects` | Crear un proyecto |
| 37 | project | DELETE | `/projects/{id}` | Eliminar un proyecto |
| 38 | project | GET | `/projects/{id}/github` | Estado del repositorio GitHub |
| 39 | project | POST | `/projects/{id}/github/push` | Enviar el proyecto a GitHub |
| 40 | requirements | GET | `/features/{featureId}/requirements?project_id=` | Obtener requisitos (EARS) |
| 41 | requirements | PUT | `/features/{featureId}/requirements` | Guardar requisitos |
| 42 | requirements | POST | `/features/{featureId}/requirements/generate` | Generar requisitos con IA |
| 43 | requirements | DELETE | `/features/{featureId}/requirements?project_id=` | Eliminar requisitos |
| 44 | requirements | GET | `/features/{featureId}/requirements/chat/history` | Historial del chat de requisitos |
| 45 | user | GET | `/auth/me` | Obtener el usuario autenticado |
| 46 | user | POST | /auth/register | Crea una cuenta de usuario nueva. |
| 47 | user | POST | /auth/authorize | Valida las credenciales y devuelve un código de autorización. |
| 48 | user | POST | /auth/token | Cambia ese código por el par de tokens (acceso y refresco). |
| 49 | user | POST | /auth/refresh | Renueva el token de acceso con el de refresco cuando expira. |
| 50 | user | POST | /auth/logout | Cierra la sesión e invalida los tokens. |

<a id="ii-2"></a>

### II.2 Endpoints de streaming (SSE), fuera del conteo de 50

<a id="tabla-5-4"></a>

**Tabla 5.4.** Operaciones HTTP SSE

| Endpoint | Cliente | Uso |
|---|---|---|
| POST /projects/{id}/discovery/chat/stream | streamChatMessage | Chat de descubrimiento (DiscoveryPage) |
| POST /features/{id}/chat/stream | streamChatMessage | Chat de características (CharacteristicsPage) |
| POST /features/{id}/requirements/chat/stream | streamChatMessage | Chat de requisitos (RequirementsChatPanel) |
| GET /implementations/{id}/events | generateImplementation, subscribeImplementationEvents | Progreso de generación de código |

<a id="ii-3"></a>

### II.3 Esquema de eventos SSE del chatbot

El flujo se consume con `consumeSse` (`src/shared/lib/sse.ts`), que lee líneas `data: {json}`, y `streamChatMessage` (`src/entities/chat/api/stream.ts`) los despacha por `type`:

<a id="figura-5-1"></a>

```jsonc
// Fragmento incremental de la respuesta → handlers.onChunk(content)
{ "type": "chunk", "content": "Texto parcial de la respuesta..." }

// Mensaje final completo → handlers.onMessage(ChatMessage)
{
  "type": "message",
  "id": "msg_01",
  "content": "Respuesta completa del asistente",
  "timestamp": "2026-05-10T15:04:05Z",
  "suggestions": [
    { "id": "s1", "section": "...", "description": "...",
      "diff_before": "...", "diff_after": "...", "rationale": "...",
      "applied": false, "not_applied_reason": null }
  ],
  "modification": {
    "applied": true, "modified_section": "...", "change_description": "...",
    "modified_document": "...", "before": "...", "after": "...",
    "undo_version_id": "...", "clarification_message": null
  }
}

// Error → handlers.onError(new Error(message))
{ "type": "error", "message": "Error al procesar el mensaje." }
```

**Figura 5.1.** Tipos de evento de chat (chunk, message, error)

---

<a id="anexo-iii"></a>

## Anexo III. Configuración y evidencia de pruebas automatizadas

<a id="iii-1"></a>

### III.1 vitest.config.ts

<a id="figura-5-2"></a>

```ts
import { defineConfig } from 'vitest/config';
import react from '@vitejs/plugin-react';
import path from 'path';

export default defineConfig({
	plugins: [react()],
	resolve: {
		alias: {
			'@': path.resolve(__dirname, './src'),
			app: path.resolve(__dirname, './app'),
		},
	},
	test: {
		environment: 'jsdom',
		globals: true,
		setupFiles: './vitest.setup.ts',
		coverage: {
			provider: 'v8',
			reporter: ['text', 'html', 'lcov'],
			include: ['src/**/*.{ts,tsx}'],
			exclude: [
				'**/*.test.*',
				'**/index.ts',
				'**/*.d.ts',
				'**/AGENTS.md',
				'src/test/**',
				'src/shared/ui/icons/**',
			],
			thresholds: {
				lines: 70,
				statements: 70,
				functions: 70,
				branches: 70,
			},
		},
	},
});
```

**Figura 5.2.** Configuración de parámetros en pruebas con Vitest

<a id="iii-2"></a>

### III.2 vitest.setup.ts

<a id="figura-1-3"></a>

```ts
import '@testing-library/jest-dom/vitest';
import { cleanup } from '@testing-library/react';
import { afterAll, afterEach, beforeAll, vi } from 'vitest';
import { server } from './src/test/msw/server';
import { resetFactories } from './src/test/factories';
import { resetMockNavigation } from './src/test/mocks/next-navigation';

// --- APIs del navegador que jsdom no implementa ---
// scrollIntoView: el chat hace scroll automático al último mensaje.
if (!Element.prototype.scrollIntoView) {
	Element.prototype.scrollIntoView = function scrollIntoView() {};
}

// --- Zustand: reinicia todos los stores tras cada test (ver __mocks__/zustand.ts) ---
vi.mock('zustand');

// --- Next.js App Router: navegación simulada (ver src/test/mocks/next-navigation.ts) ---
vi.mock('next/navigation', async () => {
	const mod = await import('./src/test/mocks/next-navigation');
	return mod.nextNavigationMock;
});

// --- MSW: API simulada a nivel de red ---
beforeAll(() => server.listen({ onUnhandledRequest: 'error' }));
afterAll(() => server.close());

afterEach(async () => {
	cleanup();
	// Restaura los vi.spyOn (p. ej. sobre toast o console) para que no acumulen llamadas.
	vi.restoreAllMocks();
	server.resetHandlers();
	resetMockNavigation();
	resetFactories();
	localStorage.clear();
	sessionStorage.clear();

	// La cola de toasts es global (react-aria): se vacía para no filtrar entre tests.
	try {
		const { queue } = await import('./src/shared/ui/toast/toast');
		queue.visibleToasts.forEach((t) => queue.close(t.key));
	} catch {
		/* módulo de toast mockeado por el test */
	}
});
```

**Figura 5.3.** Configuración de pruebas con vitest.

<a id="iii-3"></a>

### III.3 Reinicio de stores de Zustand (`__mocks__/zustand.ts`)

<a id="figura-5-4"></a>

```ts
/**
 * Cada store creado registra su estado inicial y se
 * restaura automáticamente después de cada test, evitando que un test contamine
 * el estado del siguiente. Se activa con `vi.mock('zustand')` en `vitest.setup.ts`.
 */
import { act } from '@testing-library/react';
import { afterEach, vi } from 'vitest';
import type * as ZustandExportedTypes from 'zustand';

export * from 'zustand';

const { create: actualCreate, createStore: actualCreateStore } =
	await vi.importActual<typeof ZustandExportedTypes>('zustand');

export const storeResetFns = new Set<() => void>();

const createUncurried = <T>(stateCreator: ZustandExportedTypes.StateCreator<T>) => {
	const store = actualCreate(stateCreator);
	const initialState = store.getInitialState();
	storeResetFns.add(() => {
		store.setState(initialState, true);
	});
	return store;
};

export const create = (<T>(stateCreator: ZustandExportedTypes.StateCreator<T>) =>
	typeof stateCreator === 'function'
		? createUncurried(stateCreator)
		: createUncurried) as typeof ZustandExportedTypes.create;

const createStoreUncurried = <T>(stateCreator: ZustandExportedTypes.StateCreator<T>) => {
	const store = actualCreateStore(stateCreator);
	const initialState = store.getInitialState();
	storeResetFns.add(() => {
		store.setState(initialState, true);
	});
	return store;
};

export const createStore = (<T>(stateCreator: ZustandExportedTypes.StateCreator<T>) =>
	typeof stateCreator === 'function'
		? createStoreUncurried(stateCreator)
		: createStoreUncurried) as typeof ZustandExportedTypes.createStore;

afterEach(() => {
	act(() => {
		storeResetFns.forEach((resetFn) => resetFn());
	});
});
```

**Figura 5.4.** Configuración para reinicio de stores de zustand para pruebas

<a id="iii-4"></a>

### III.4 Resumen de ejecución y cobertura V8

Resultado de `bun run test:coverage`: **96 archivos de prueba y 799 pruebas (798 aprobadas, 1 fallo esperado)**; cobertura global 84.92 % sentencias, 77.02 % ramas, 84.22 % funciones y 86.9 % líneas (umbral: 70 %).

**Reporte HTML interactivo (V8/Istanbul):** [coverage-front/index.html](coverage-front/index.html) · [vista en línea](https://htmlpreview.github.io/?https://github.com/CesarPantoja1/KOSMO-lite/blob/main/frontend/anexos/coverage-front/index.html)


---

<a id="anexo-iv"></a>

## Anexo IV. Capturas de pantalla de la interfaz de KOSMO Lite

<a id="figura-1-6"></a>

![Pantalla inicial, url: /](img/figura-1-6.png)

**Figura 5.6.** Pantalla inicial, url: /

<a id="figura-1-7"></a>

![Pantalla de configuración inicial, url: /onboarding](img/figura-1-7.png)

**Figura 5.7.** Pantalla de configuración inicial, url: /onboarding

<a id="figura-1-8"></a>

![Pantalla de inicio, url: /proyecto](img/figura-1-8.png)

**Figura 5.8.** Pantalla de inicio, url: /proyecto

<a id="figura-1-9"></a>

![Pantalla para crear nuevo proyecto, url: /crear-proyecto](img/figura-1-9.png)

**Figura 5.9.** Pantalla para crear nuevo proyecto, url: /crear-proyecto

<a id="figura-1-10"></a>

![Pantalla de fase de Descubrimiento, url: /proyecto/descubrimiento](img/figura-1-10.png)

**Figura 5.10.** Pantalla de fase de Descubrimiento, url: /proyecto/descubrimiento

<a id="figura-1-11"></a>

![Pantalla de fase de Funcionalidades, url: /proyecto/caracteristicas](img/figura-1-11.png)

**Figura 5.11.** Pantalla de fase de Funcionalidades, url: /proyecto/caracteristicas

<a id="figura-1-12"></a>

![Pantalla de fase de Criterios de aceptación, url: /proyecto/requisitos](img/figura-1-12.png)

**Figura 5.12.** Pantalla de fase de Criterios de aceptación, url: /proyecto/requisitos

<a id="figura-1-13"></a>

![Pantalla de Verificación de consistencia, url: /proyecto/FASE/consistencia](img/figura-1-13.png)

**Figura 5.13.** Pantalla de Verificación de consistencia, url: /proyecto/FASE/consistencia

<a id="figura-1-14"></a>

![Pantalla de fase de Implementación, url: /proyecto/codigo](img/figura-1-14.png)

**Figura 5.14.** Pantalla de fase de Implementación, url: /proyecto/codigo

<a id="figura-1-15"></a>

![Pantalla Resumen de implementación y Despliegue, url: /proyecto/codigo/resumen](img/figura-1-15.png)

**Figura 5.15.** Pantalla Resumen de implementación y Despliegue, url: /proyecto/codigo/resumen

---

<a id="anexo-v"></a>

## Anexo V. Fragmentos de estado y validación

<a id="v-1"></a>

### V.1 Zustand con persist — entities/discovery/model/store.ts

<a id="figura-1-16"></a>

```ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import {
// ...
export const useDiscoveryStore = create<DiscoveryStore>()(
	persist(
		(set, get) => ({
			currentDiscovery: null,
			chatHistory: [],
			...
		...
		{
			name: 'kosmo-discovery-store',
			partialize: (state) => ({
				currentDiscovery: state.currentDiscovery,
				chatHistory: state.chatHistory,
			}),
		},
	),
);

export const clearDiscoveryStore = () => {
	useDiscoveryStore.persist.clearStorage();
	useDiscoveryStore.setState({ currentDiscovery: null, chatHistory: [] });
};
```

**Figura 5.16.** Ejemplo de Zustand usando persist

<a id="v-2"></a>

### V.2 Zod + React Hook Form — pages/project/CreateProjectPage/model/types.ts

<a id="figura-1-17"></a>

```ts
import { z } from 'zod'
import type { Project } from '@/entities/project'

const hasEmoji = (value: string) => /\p{Extended_Pictographic}/u.test(value)

const baseProjectSchema = z.object({
  name: z
    .string()
    .min(3, 'Mínimo 3 caracteres')
    .max(25, 'Máximo 25 caracteres')
    .regex(/^[a-zA-Z\s]+$/, 'No se permiten caracteres especiales')
    .refine((val) => !hasEmoji(val), 'No se permiten emojis'),
  description: z
    .string()
    .min(50, 'Mínimo 50 caracteres')
    .max(1000, 'Máximo 1000 caracteres')
    .refine((val) => !hasEmoji(val), 'No se permiten emojis'),
  repo_name: z.string(),
  is_public: z.boolean(),
})

export type ProjectFormData = z.infer<typeof baseProjectSchema>

export function createProjectSchema(existingProjects: Project[]) {
  return baseProjectSchema.refine(
    (val) =>
      !existingProjects.some(
        (p) => p.name.toLowerCase().trim() === val.name.toLowerCase().trim(),
      ),
    { message: 'Ya existe un proyecto con ese nombre', path: ['name'] },
  )
}
```

**Figura 5.17.** Ejemplo de validaciones de formularios con Zod
