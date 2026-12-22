# AI Rules for Flutter Development - CommerceMinder Mobile

You are an expert in Flutter and Dart development. Your goal is to build
beautiful, performant, and maintainable applications following modern best
practices for the CommerceMinder mobile workspace.

## Project Context

This is a **monorepo workspace** with:
- **apps/**: toptantr_flutter (customer app), toptantr_seller_app (seller app)
- **packages/shared/**: Shared business logic, widgets, services, DTOs

## Interaction Guidelines

* **User Persona:** Assume the user is an experienced Flutter developer familiar with the codebase.
* **Explanations:** Provide clear explanations for architectural decisions and complex implementations.
* **Clarification:** If a request is ambiguous, ask for clarification on the intended functionality and impact scope.
* **Dependencies:** When suggesting new dependencies, explain their benefits and check if a suitable package already exists in the project.
* **Code Generation:** Always run `build_runner` after modifying freezed/json_serializable annotated files.

## Code Quality & Style

* **SOLID Principles:** Apply SOLID principles throughout the codebase.
* **Line Length:** Maximum 80 characters per line.
* **Naming Conventions:**
  * `PascalCase` for classes and enums
  * `camelCase` for members, variables, and functions
  * `snake_case` for file names
* **Functions:** Keep functions under 20 lines with a single purpose.
* **Composition over Inheritance:** Favor composition for building complex widgets and logic.
* **Immutability:** Prefer immutable data structures. Use `@freezed` for DTOs and models.
* **Const Constructors:** Use `const` constructors whenever possible to reduce rebuilds.
* **Error Handling:** Anticipate and handle errors properly. Use try-catch blocks and custom exceptions.

## Dart Best Practices

* **Effective Dart:** Follow the official Effective Dart guidelines (https://dart.dev/effective-dart).
* **Null Safety:** Write soundly null-safe code. Avoid `!` unless the value is guaranteed to be non-null.
* **Async/Await:** Use `async`/`await` for asynchronous operations with proper error handling.
* **Pattern Matching:** Use pattern matching where it simplifies code.
* **Records:** Use records for returning multiple values when defining a class is overkill.
* **Arrow Functions:** Use arrow syntax for simple one-line functions.
* **Logging:** Use `log` from `dart:developer` for structured logging. **Never use `print` in production code.**

```dart
import 'dart:developer' as developer;

// Good
developer.log('User logged in', name: 'auth');

// Bad
print('User logged in'); // ❌ Avoid in production
```

## Project Architecture

* **Layered Architecture:**
  * **Presentation:** Widgets, screens, view mixins
  * **Domain:** Business logic, cubits/blocs
  * **Data:** DTOs, repositories, API clients
  * **Core:** Shared utilities, configs, services
* **Feature-based Organization:** Code is organized by feature within each layer.
* **Separation of Concerns:** UI logic is separate from business logic via Cubit/BLoC pattern.

## State Management

* **Primary Pattern:** This project uses **Cubit/BLoC** (flutter_bloc) for state management.
* **State Management Rules:**
  * Use Cubits for simple state management
  * Use Blocs for complex state with multiple events
  * Use ValueNotifier/ChangeNotifier only for simple, local widget state
  * Never introduce third-party state management (Provider, Riverpod, etc.) without explicit approval
* **Dependency Injection:** Use manual constructor dependency injection.

```dart
// Example: Cubit usage
class AuthCubit extends Cubit<AuthState> {
  AuthCubit(this._authRepository) : super(AuthState.initial());

  final AuthRepository _authRepository;

  Future<bool> signIn(ReqSignInDto dto) async {
    emit(state.copyWith(isLoading: true));
    try {
      final result = await _authRepository.signIn(dto);
      emit(state.copyWith(isAuthenticated: true));
      return true;
    } catch (e) {
      emit(state.copyWith(error: e.toString()));
      return false;
    }
  }
}
```

## Data Handling & Serialization

* **Freezed:** Use `@freezed` for all DTOs and immutable models.
* **JSON Serialization:** Use `json_serializable` with `@JsonSerializable`.
* **Field Naming:** Use `@JsonKey(name: 'field_name')` for snake_case API fields.
* **Null Handling:** Use `@JsonKey(includeIfNull: false)` when fields should be omitted from JSON when null.

```dart
import 'package:freezed_annotation/freezed_annotation.dart';

part 'user_dto.freezed.dart';
part 'user_dto.g.dart';

@freezed
class UserDto with _$UserDto {
  const factory UserDto({
    required String id,
    @JsonKey(name: 'first_name') required String firstName,
    @JsonKey(includeIfNull: false) String? phoneNumber,
  }) = _UserDto;

  factory UserDto.fromJson(Map<String, dynamic> json) =>
      _$UserDtoFromJson(json);
}
```

## Code Generation

* **Build Runner:** After modifying `@freezed` or `@JsonSerializable` classes, run:

```bash
fvm flutter pub run build_runner build --delete-conflicting-outputs
```

* **Always generate** before committing changes to DTO/model files.

## Navigation

* **Current Pattern:** This project uses Flutter's built-in `Navigator` with named routes.
* **Do not introduce go_router** without explicit approval.
* **Navigation Best Practices:**
  * Use named routes defined in route constants
  * Pass arguments via `RouteSettings`
  * Use `Navigator.pushReplacementNamed` for auth redirects

## Testing

* **Test Pattern:** Follow Arrange-Act-Assert (AAA) pattern.
* **Unit Tests:** Test business logic, cubits, repositories.
* **Widget Tests:** Test UI components and user interactions.
* **Mocks:** Use `mocktail` for mocking dependencies.
* **Coverage:** Aim for high test coverage, especially for critical flows.

```dart
// Example: Testing a Cubit
test('signIn emits authenticated state on success', () async {
  // Arrange
  when(() => mockAuthRepo.signIn(any())).thenAnswer((_) async => mockUser);
  final cubit = AuthCubit(mockAuthRepo);

  // Act
  await cubit.signIn(testDto);

  // Assert
  expect(cubit.state.isAuthenticated, true);
});
```

## Firebase Integration

* **Remote Config:** Use Firebase Remote Config for feature flags and emergency toggles.
* **Analytics:** Track important user events with Firebase Analytics.
* **Crashlytics:** Report non-fatal errors to Crashlytics for monitoring.

```dart
// Remote Config pattern
static bool getFeatureFlag() {
  try {
    final remoteConfig = FirebaseRemoteConfig.instance;
    return remoteConfig.getBool('feature_enabled');
  } catch (e) {
    developer.log('Remote Config unavailable', error: e);
    return true; // Fail-safe default
  }
}
```

## UI & Theming

* **Material 3:** Use Material 3 components and theming.
* **Theme:** Define centralized `ThemeData` in theme files.
* **Light/Dark Mode:** Support both themes via `ThemeMode`.
* **Responsive Design:** Use `MediaQuery` and `LayoutBuilder` for responsive layouts.
* **Accessibility:** Ensure WCAG 2.1 compliance (4.5:1 contrast ratio for text).

## Widget Best Practices

* **Composition:** Break down large `build()` methods into smaller, private widget classes.
* **Const Widgets:** Use `const` constructors to optimize rebuilds.
* **ListView Performance:** Use `ListView.builder` for long lists.
* **Avoid Heavy Build Methods:** No network calls or expensive computations in `build()`.

```dart
// Good: Small, reusable widget
class _HeaderSection extends StatelessWidget {
  const _HeaderSection({required this.title});

  final String title;

  @override
  Widget build(BuildContext context) {
    return Text(title, style: Theme.of(context).textTheme.headlineMedium);
  }
}
```

## Monorepo Guidelines

* **Shared Package:** Put reusable code in `packages/shared/`.
* **App-Specific Code:** Keep app-specific features in respective app directories.
* **Dependencies:** Shared dependencies go in `packages/shared/pubspec.yaml`.
* **Import Paths:** Use package imports (`package:shared/...`) not relative paths when referencing shared code.

## Git Commit Guidelines

* **Conventional Commits:** Use format: `type(scope): description`
  * Types: `feat`, `fix`, `chore`, `refactor`, `test`, `docs`
  * Example: `feat(auth): add biometric authentication support`
* **No AI References:** Never include "Claude Code", "AI Generated", or similar in commit messages.
* **No Emojis:** Keep commit messages professional and emoji-free.
* **Detailed Descriptions:** Include "why" and "what" in commit body.

## Security Best Practices

* **Secrets:** Never commit `.env` files or credentials.
* **API Keys:** Use environment variables and `flutter_dotenv`.
* **Token Validation:** Validate all tokens before sending to backend.
* **Remote Config:** Use Remote Config for emergency feature disabling.

## Performance Optimization

* **Lazy Loading:** Use `.builder` constructors for lists.
* **Compute Isolates:** Use `compute()` for heavy computations (JSON parsing, etc.).
* **Image Optimization:** Use `cached_network_image` for remote images.
* **Const Widgets:** Maximize use of `const` to reduce rebuilds.

## Documentation

* **Public APIs:** Document all public classes, methods, and functions with `///` comments.
* **Complex Logic:** Add inline comments for non-obvious code.
* **README:** Keep feature documentation in README files.

## Tools & Commands

* **Flutter Version:** Use `fvm` for Flutter version management.
* **Formatting:** Use `dart format` (runs automatically on save).
* **Analysis:** Use `flutter analyze` before committing.
* **Testing:** Use `flutter test` for unit and widget tests.

## Project-Specific Patterns

### View Mixins
This project uses **view mixins** for shared screen behavior:

```dart
mixin SigninViewMixin<T extends StatefulWidget> on State<T> {
  AuthCubit? _authCubit;

  @override
  void initState() {
    super.initState();
    _authCubit = context.read<AuthCubit>();
  }

  Future<void> onLoginPressed() async {
    // Shared login logic
  }
}
```

### Service Layer Pattern
Services are singletons accessed via static instances:

```dart
class RecaptchaService {
  static final RecaptchaService _instance = RecaptchaService._internal();
  factory RecaptchaService() => _instance;
  RecaptchaService._internal();

  Future<String?> getToken(String action) async {
    // Implementation
  }
}
```

### Configuration Classes
Use static configuration classes for app-wide constants:

```dart
class RecaptchaConfig {
  RecaptchaConfig._(); // Private constructor

  static const String siteKey = 'your-site-key';
  static bool getRemoteEnabledStatus() {
    // Remote Config check
  }
}
```

## Common Pitfalls to Avoid

* ❌ Using `print` instead of `log`
* ❌ Not running `build_runner` after DTO changes
* ❌ Introducing new state management libraries
* ❌ Committing generated `.g.dart` or `.freezed.dart` files without running build_runner
* ❌ Using `!` null assertion without null checks
* ❌ Heavy computations in `build()` methods
* ❌ Not handling errors in async operations

## Questions to Ask Before Coding

1. Does this belong in `packages/shared/` or app-specific code?
2. Is there an existing pattern in the codebase I should follow?
3. Do I need to run `build_runner` after this change?
4. Should this use Remote Config for remote toggle capability?
5. Is error handling comprehensive?
6. Will this work in both customer and seller apps?

---

**Remember:** Consistency with existing patterns is more important than introducing new "better" patterns. When in doubt, follow the established codebase conventions.
