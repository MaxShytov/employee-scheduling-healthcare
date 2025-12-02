# Architecture Documentation

MedShift Scheduler - Django healthcare employee scheduling system for Swiss medical facilities.

## Technology Stack

| Layer | Technology |
|-------|------------|
| Backend | Django 5.0, Python 3.12 |
| Database | PostgreSQL 15.8 |
| Cache | Redis |
| Frontend | Bootstrap 5.3, Material Design 3 |
| Infrastructure | Docker, Docker Swarm, Traefik, Nginx |

## Project Structure

```
medshift-scheduler/
├── config/                 # Django configuration
│   ├── settings/
│   │   ├── base.py        # Common settings
│   │   ├── development.py # Debug, console email
│   │   └── production.py  # Production settings
│   ├── urls.py            # Root URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── apps/                   # Django applications
│   ├── core/              # Shared utilities
│   ├── accounts/          # Authentication
│   ├── employees/         # Employee management
│   ├── schedules/         # Shift scheduling
│   └── dashboard/         # Analytics dashboard
├── templates/
│   ├── layouts/           # Base templates
│   └── core/components/   # Reusable UI components
├── static/                # CSS, JS, images
├── media/                 # User uploads
├── locale/                # Translation files
└── requirements/          # Dependencies
```

## Django Applications

### Core App (`apps/core/`)
Shared utilities and base classes used across all apps.

**Models:**
- `TimeStampedModel` - Abstract base with `created_at`, `updated_at`
- `SoftDeleteModel` - Soft delete with `is_active`, `deleted_at`
- `Address` - Reusable address model with international support

**Views:**
- `BaseListView` - Base ListView with pagination (default: 25 items)
- `FilterMixin` - Declarative filtering using FilterSet classes
- `BreadcrumbMixin` - Breadcrumb navigation support
- `ProtectedDeleteMixin` - Prevents deletion with FK references

**Filters (`apps/core/filters.py`):**
- `TextFilter` - Text search with icontains, multi-field support
- `ChoiceFilter` - Dropdowns from queryset or static choices
- `BooleanFilter` - True/False with button-style rendering
- `DateFilter`, `NumberFilter` - Date and numeric inputs
- `FilterSet` - Container for declarative filter definitions

**Cache (`apps/core/cache.py`):**
- `make_key()` - Generate namespaced cache keys
- `make_params_hash()` - Hash request params for cache invalidation
- `get_or_set_stats()` - Cache statistics with configurable TTL

### Accounts App (`apps/accounts/`)
Authentication and user management.

**Models:**
- `User` - Custom user model (email as USERNAME_FIELD)
  - Fields: email, phone, country, date_of_birth, profile_picture
  - Methods: `get_full_name()`, `initials`, `profile_picture_url`
- `PasswordResetToken` - Token-based password reset

**Key Features:**
- Email-based authentication
- Swiss phone validation
- Profile picture with safe URL handling

### Employees App (`apps/employees/`)
Core employee and organizational management.

**Models:**
- `Department` - Organizational units (ER, ICU, etc.)
  - Fields: name, code, manager, is_active, effective dates
  - Properties: `employee_count`, `active_employee_count`

- `Position` - Job roles (RN, MD, PA, etc.)
  - Fields: title, code, requires_certification, hourly rate range
  - Properties: `rate_range_display`

- `Location` - Physical facilities/clinics
  - Fields: name, code, address (via Address FK), contact info, manager
  - Properties: `full_address`, `country_flag`, `google_maps_url`

- `Employee` - Employee profiles linked to User
  - Relationships: Department (PROTECT), Position (PROTECT), Location (PROTECT)
  - Fields: employee_id, employment_type, hire_date, hourly_rate, weekly_hours
  - Properties: `years_of_service`, `status_display`

- `EmployeeDocument` - Document attachments (contracts, certificates)
  - Types: contract, certificate, license, resume, reference, other
  - Properties: `is_expired`, `days_until_expiry`

### Schedules App (`apps/schedules/`)
Shift scheduling and workforce management.

**Models:**
- `Shift` - Employee shifts
  - Fields: employee (nullable for open shifts), location, position, datetime range
  - Status: draft, published, approved, completed, cancelled
  - Validation: overlap check, max 24h duration, break validation
  - Properties: `duration_hours`, `is_open_shift`, `is_ongoing`

- `Unavailability` - Employee time off
  - Reasons: vacation, sick, personal, training, other
  - Supports recurring patterns via JSON

- `ShiftTemplate` - Reusable shift patterns
  - Fields: location, position, time range, days of week
  - Properties: `duration_hours`

- `ShiftSwapRequest` - Shift exchange requests
  - Status flow: pending → accepted → approved/rejected → completed

### Dashboard App (`apps/dashboard/`)
Analytics and reporting dashboard. Currently placeholder for future development.

### Conversations App (`apps/conversations/`)
AI-powered conversation management for external channels (WhatsApp, Email, Voice).

**Models:**
- `Conversation` - Conversation session with external party
  - Channels: WhatsApp, Email, Voice (TextChoices)
  - Status: active, closed, archived (TextChoices)
  - Multi-language support (fr, en, de, it, es)
  - Context storage (JSONField) for AI conversation state
  - Optional link to Employee (SET_NULL)
  - Indexes: (channel, channel_identifier), status, -updated_at

- `Message` - Individual message within conversation
  - Roles: user, assistant, system (TextChoices)
  - Content (TextField) - message text
  - Metadata (JSONField) - channel-specific data (message_id, timestamps, etc.)
  - CASCADE deletion with conversation
  - Index: (conversation, created_at)

**Services:**
- **ConversationOrchestrator** - Main service for managing AI conversations
  - Conversation lifecycle: get_or_create, message management
  - Message history building (last 20 for context)
  - Multi-language system prompts (MedAssist virtual assistant)
  - Dynamic context injection (employee info, custom data)
  - AI response generation with fallback handling
  - Language-specific error messages

**Admin:**
- ConversationAdmin with MessageInline
- MessageAdmin with short_content display

**Status:** Phase 2 complete - models, admin, and AI orchestration configured

### Channels App (`apps/channels/`)
External communication channel integrations.

**WhatsApp Integration (`apps/channels/whatsapp/`):**
- Meta WhatsApp Business API integration (planned for Phase 3)
- Webhook handling for incoming messages
- Celery async processing
- Signature verification
- Message sending via Graph API

**Status:** App structure created, awaiting Phase 3 implementation

### Integrations App (`apps/integrations/`)
Third-party service integrations.

**AI Providers (`apps/integrations/ai_providers/`):**
- **BaseAIProvider** - Abstract base class for AI provider implementations
  - Interface: `generate_response()`, `is_configured()`
  - Enables integration of multiple AI providers

- **ClaudeProvider** - Anthropic Claude AI integration
  - SDK: anthropic>=0.18.0 (v0.75.0 installed)
  - Models: claude-3-haiku (default), sonnet, opus
  - Lazy-loaded client for performance
  - Configuration via Django settings (ANTHROPIC_API_KEY, CLAUDE_MODEL, CLAUDE_MAX_TOKENS)
  - Error handling with logging
  - Model and token override support

**Status:** Phase 2 complete - Claude AI fully integrated and tested

## Model Relationships

```
User (1) ──────────── (0..1) Employee
                           │
                           ├── (N:1) Department ──── (0..1) User (manager)
                           ├── (N:1) Position
                           ├── (N:1) Location ────── (0..1) User (manager)
                           │                    └── (0..1) Address
                           ├── (1:N) EmployeeDocument
                           └── (1:N) Conversation (via Employee, optional)

Employee (1) ────────── (N) Shift
                    └── (N) Unavailability

Shift ── ShiftSwapRequest ── Employee (target)

Conversation (1) ────── (N) Message (CASCADE)
```

**Foreign Key Patterns:**
- `PROTECT`: Department, Position, Location (prevents deletion with references)
- `CASCADE`: Employee→Documents, Employee→Shifts
- `SET_NULL`: Manager relationships

## View Architecture

### Class Hierarchy
```
Django Class-Based Views
    └── BaseListView (core)
            └── FilterMixin + BreadcrumbMixin + LoginRequired + PermissionRequired
```

### Mixin Order (Important!)
```python
class EmployeeListView(
    EmployeeTableMixin,      # App-specific
    FilterMixin,             # Core filtering
    BreadcrumbMixin,         # Breadcrumbs
    LoginRequiredMixin,      # Django auth
    PermissionRequiredMixin, # Permissions
    BaseListView             # Base (MUST be last)
):
```

### Statistics Pattern
Statistics must recalculate based on active filters:
```python
def get_context_data(self, **kwargs):
    full_queryset = self.get_queryset()  # Before pagination
    context = super().get_context_data(**kwargs)
    context['stats_cards'] = self.get_statistics(full_queryset)
    return context
```

## Template Component System

### Layout Components
- `dashboard_layout.html` - Main authenticated layout
- `auth_layout.html` - Login/registration pages
- `detail_layout.html` - Detail pages (sidebar + content)
- `form_container.html` - Form wrapper with MD3 styling

### Atomic Block Components (`templates/core/components/blocks/`)
- `avatar_header.html` - Avatar + name + badge
- `field.html` - Icon + label + value
- `section_header.html` - Section title
- `divider.html` - Horizontal separator

### Data Components
- `data_table.html` - Tables with sorting, pagination
- `stat_card.html` - Statistics cards
- `filter_bar.html` - Filter UI rendering
- `pagination.html` - Page navigation

### Block System for Detail Views
```python
sidebar_blocks = [
    {'type': 'avatar_header', 'icon': 'business', 'name': obj.name},
    {'type': 'divider'},
    {'type': 'section_header', 'icon': 'info', 'title': _('Info')},
    {'type': 'field', 'icon': 'person', 'label': _('Manager'), 'value': name},
]
```

## URL Structure

| Path | App | Description |
|------|-----|-------------|
| `/` | - | Redirects to login |
| `/admin/` | Django | Admin interface |
| `/accounts/` | accounts | Authentication |
| `/dashboard/` | dashboard | Main dashboard |
| `/employees/` | employees | Employee CRUD |
| `/help/` | core | Documentation |
| `/i18n/` | Django | Language switching |

## Configuration

### Settings Split
- `base.py` - Common settings (database, apps, middleware)
- `development.py` - DEBUG=True, debug toolbar, console email
- `production.py` - Security settings, production email

### Key Settings
```python
AUTH_USER_MODEL = 'accounts.User'
TIME_ZONE = 'Europe/Zurich'
LANGUAGES = [('en', 'English'), ('fr', 'Français'), ('de', 'Deutsch'), ...]

PAGINATION_DEFAULTS = {
    'default': 25, 'employees': 25, 'departments': 12, ...
}

CACHE_TIMEOUTS = {'stats': 300}  # 5 minutes
CACHE_NS = 'esh'  # Cache key prefix
```

## Internationalization

**Supported Languages:** English (default), French, German, Italian, Spanish

**Translation Workflow:**
1. Wrap strings with `_()` or `{% trans %}`
2. Run `python manage.py makemessages -l fr -l de -l it -l es`
3. Edit `.po` files or use `translate_basic.py`
4. Compile with `python manage.py compilemessages`

## Swiss Healthcare Features

- **Timezone:** Europe/Zurich
- **Currency:** Swiss Francs (CHF)
- **Phone validation:** Swiss format (+41 XX XXX XX XX)
- **Cantonal support:** Via SWISS_CANTON setting
- **Planned:** FMH certifications, TARMED billing, KVG/LAMal compliance

## Database Design Principles

1. All models inherit `TimeStampedModel` (created_at, updated_at)
2. Use `is_active` for soft delete on critical models
3. Add indexes for frequently filtered/joined fields
4. Use `related_name` for all ForeignKeys
5. Implement `__str__()` and `get_absolute_url()`

## Caching Strategy

- Statistics cached for 5 minutes (configurable)
- Cache keys include filter params hash for invalidation
- Redis backend for distributed caching

## Security

- Email-based authentication (no username)
- Permission-based access control on all views
- CSRF protection enabled
- Protected deletion for critical relationships
- File upload validation

## Development Workflow

```bash
# Start services
docker-compose up -d

# Run migrations
python manage.py migrate

# Run tests
pytest --cov=apps

# Format code
black .

# Check linting
flake8
```

## Deployment

**Development:** Docker Compose (PostgreSQL, Redis, pgAdmin)

**Production:** Docker Swarm with:
- Traefik (load balancing, SSL)
- Nginx (reverse proxy)
- Secrets management for sensitive data
