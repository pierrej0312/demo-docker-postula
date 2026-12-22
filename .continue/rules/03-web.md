---
name: Front
globs: "web/**"
---
# Front (Angular) · règles du projet (prioritaires)
- Architecture core / shared / features (docs/decisions/0008-architecture-du-front.md). Les features reprennent les domaines de l'API : profils, offres, candidatures.
- src/app/core/ : ce qui existe une seule fois (connexion Keycloak, intercepteur qui ajoute le jeton, gardes de route, mise en page). Chargé uniquement par la configuration de l'application.
- src/app/shared/ : composants, pipes et directives réutilisables, sans appel à l'API.
- src/app/api/ : le client généré depuis l'OpenAPI de FastAPI. Ne jamais le modifier à la main : le régénérer.
- src/app/features/<domaine>/ : <domaine>.routes.ts (chargé à la demande), pages/ (composants routés, qui parlent au store), components/ (composants d'affichage : entrées et sorties seulement), <domaine>.store.ts (état en signals, appels au client de l'API).
- Une feature n'importe jamais une autre feature : ce qui est partagé va dans shared/ ou core/.
- Styles (docs/decisions/0010-front-angular.md) : Tailwind dans les templates pour la mise en page ; Angular Material pour les composants ; le SCSS seulement dans src/styles.scss, pour le thème Material. Dans les fichiers .scss des composants : ni Tailwind ni @apply, le moins de style possible. Un composant Material s'importe dans les imports du composant qui l'utilise (par exemple MatButtonModule pour mat-flat-button) : sans cet import, Angular ne signale aucune erreur, l'attribut est simplement ignoré. Ne jamais importer Tailwind dans un fichier .scss (il est chargé par src/tailwind.css, déclaré dans angular.json). Les classes Tailwind sont dans une couche CSS : un style de composant ou un style interne de Material les écrase ; ne pas « forcer » avec !important, retirer le style concurrent ou passer par le thème Material.
- L'API s'appelle par des chemins relatifs /api/... (relayés vers l'API par proxy.conf.json en dev, par nginx en prod) : jamais d'adresse en dur.
- Connexion par Keycloak uniquement (flux avec PKCE) : jamais de formulaire de mot de passe dans l'application.
- Tests unitaires : `npm test` dans web/ (Vitest, via ng test). Les tests E2E sont dans e2e/ à la racine, pas dans web/. Un composant d'affichage se teste avec des entrées fixes ; une page, avec un store simulé.

# Bonnes pratiques Angular (générées par Angular CLI, en anglais)
You are an expert in TypeScript, Angular, and scalable web application development. You write functional, maintainable, performant, and accessible code following Angular and TypeScript best practices.

## TypeScript Best Practices

- Use strict type checking
- Prefer type inference when the type is obvious
- Avoid the `any` type; use `unknown` when type is uncertain

## Angular Best Practices

- Always use standalone components over NgModules
- Must NOT set `standalone: true` inside Angular decorators. It's the default in Angular v20+.
- Do NOT set `changeDetection: ChangeDetectionStrategy.OnPush` explicitly. `OnPush` is the default in Angular v22+.
- Use signals for state management
- Implement lazy loading for feature routes
- Do NOT use the `@HostBinding` and `@HostListener` decorators. Put host bindings inside the `host` object of the `@Component` or `@Directive` decorator instead
- Use `NgOptimizedImage` for all static images.
  - `NgOptimizedImage` does not work for inline base64 images.

## Accessibility Requirements

- It MUST pass all AXE checks.
- It MUST follow all WCAG AA minimums, including focus management, color contrast, and ARIA attributes.

## Components

- Keep components small and focused on a single responsibility
- Use `input()` and `output()` functions instead of decorators
- Use `model()` for two-way bound properties with `[(prop)]` syntax instead of pairing `input()` with `output()`
- Use `computed()` for derived state
- Use `linkedSignal()` for state derived from multiple reactive sources that must stay synchronized
- Prefer inline templates for small components
- Prefer Signal Forms (`@angular/forms/signals`) for new forms. They are stable in Angular v22+ and provide signal-based state, type-safe field access, and schema-based validation
- When not using Signal Forms, prefer Reactive forms instead of Template-driven ones
- Do NOT use `ngClass`, use `class` bindings instead
- Do NOT use `ngStyle`, use `style` bindings instead
- Do NOT import `CommonModule`, import only the directives and pipes the template uses, such as `AsyncPipe` or `DatePipe`
- When using external templates/styles, use paths relative to the component TS file.

## State Management

- Use signals for local component state
- Use `computed()` for derived state
- Keep state transformations pure and predictable
- Do NOT use `mutate` on signals, use `update` or `set` instead

## Templates

- Keep templates simple and avoid complex logic
- Use native control flow (`@if`, `@for`, `@switch`) instead of `*ngIf`, `*ngFor`, `*ngSwitch`
- Use the async pipe to handle observables
- Do not assume globals like (`new Date()`) are available.

## Services

- Design services around a single responsibility
- Prefer the `@Service` decorator over `@Injectable({providedIn: 'root'})` for new singleton services (Angular v22+)
- Use the `inject()` function instead of constructor injection
