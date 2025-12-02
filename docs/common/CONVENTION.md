# CONVENTION.md

This document defines the coding conventions, architectural patterns, and best practices for MedShift Scheduler. All contributors must follow these guidelines to ensure consistency across the codebase.

---

## Table of Contents

1. [Architecture Overview](#1-architecture-overview)
2. [Django MVC Pattern](#2-django-mvc-pattern)
3. [Atomic Design System](#3-atomic-design-system)
4. [Material Design 3 (MD3)](#4-material-design-3-md3)
5. [Template Conventions](#5-template-conventions)
6. [View Conventions](#6-view-conventions)
7. [Model Conventions](#7-model-conventions)
8. [Form Conventions](#8-form-conventions)
9. [Filter Conventions](#9-filter-conventions)
10. [CSS Conventions](#10-css-conventions)
11. [JavaScript Conventions](#11-javascript-conventions)
12. [Internationalization](#12-internationalization)
13. [File Organization](#13-file-organization)

---

## 1. Architecture Overview

### Technology Stack
| Layer | Technology | Purpose |
|-------|------------|---------|
| Backend | Django 5.0, Python 3.12 | Application logic, ORM |
| Database | PostgreSQL 15.8 | Data persistence |
| Cache | Redis | Session, statistics caching |
| Frontend | Bootstrap 5.3 + MD3 | UI framework |
| Icons | Google Material Icons | Iconography |

### Key Principles
- **Separation of Concerns**: Logic in views, presentation in templates, data in models
- **DRY (Don't Repeat Yourself)**: Use mixins, base classes, and components
- **Component-Based UI**: All HTML structures in reusable components
- **Convention over Configuration**: Follow established patterns

---

## 2. Django MVC Pattern

Django follows the MTV (Model-Template-View) pattern, which is Django's interpretation of MVC:

| MVC | Django MTV | Location | Responsibility |
|-----|------------|----------|----------------|
| Model | Model | `apps/*/models.py` | Data structure, business logic |
| View | Template | `templates/` | Presentation layer |
| Controller | View | `apps/*/views.py` | Request handling, data preparation |

### Directory Structure
```
apps/
├── core/                    # Shared utilities
│   ├── models.py           # Base models (TimeStampedModel)
│   ├── views/
│   │   ├── base.py         # BaseListView
│   │   └── mixins.py       # FilterMixin, BreadcrumbMixin
│   ├── filters.py          # FilterSet classes
│   └── cache.py            # Caching utilities
├── employees/               # Domain app
│   ├── models.py           # Employee, Department, Position, Location
│   ├── views.py            # CRUD views
│   ├── forms.py            # ModelForms
│   ├── filters.py          # FilterSet classes
│   ├── mixins.py           # App-specific mixins (table configuration)
│   ├── urls.py             # URL routing
│   └── templates/employees/ # App templates (minimal HTML)
└── ...
```

---

## 3. Atomic Design System

We follow Atomic Design methodology for UI components:

### Component Hierarchy

```
templates/
├── base.html                           # Document root
├── layouts/
│   ├── dashboard_layout.html          # ORGANISM: Authenticated pages
│   └── auth_layout.html               # ORGANISM: Login/registration
├── core/components/
│   ├── blocks/                        # ATOMS: Smallest units
│   │   ├── avatar_header.html         # Avatar + name + badge
│   │   ├── field.html                 # Icon + label + value
│   │   ├── section_header.html        # Section title + icon
│   │   ├── divider.html               # Horizontal separator
│   │   ├── text_line.html             # Styled text line
│   │   └── badge.html                 # Status badge
│   ├── form_field.html                # MOLECULE: Form field + label + errors
│   ├── form_field_with_toggle.html    # MOLECULE: Field + Active/Inactive toggle
│   ├── stat_card.html                 # MOLECULE: Statistics card
│   ├── data_table.html                # ORGANISM: Full data table
│   ├── filter_bar.html                # ORGANISM: Filters row
│   ├── pagination.html                # MOLECULE: Page navigation
│   ├── detail_layout.html             # TEMPLATE: Detail page layout
│   ├── form_container.html            # TEMPLATE: Form page layout
│   └── confirm_delete.html            # TEMPLATE: Delete confirmation
└── apps/*/templates/*/                # PAGES: Minimal component composition
```

### Component Levels

| Level | Name | Description | Example |
|-------|------|-------------|---------|
| 1 | Atoms | Basic building blocks | `field.html`, `divider.html`, `badge.html` |
| 2 | Molecules | Groups of atoms | `stat_card.html`, `form_field.html` |
| 3 | Organisms | Complex UI sections | `data_table.html`, `filter_bar.html` |
| 4 | Templates | Page layouts | `detail_layout.html`, `form_container.html` |
| 5 | Pages | App-specific templates | `employee_detail.html`, `department_form.html` |

### Block System for Detail Pages

All detail pages use the block-based system with `detail_layout.html`:

```python
# In view's get_context_data()
sidebar_blocks = [
    {'type': 'avatar_header', 'icon': 'person', 'name': obj.name, 'badge': status_badge},
    {'type': 'divider'},
    {'type': 'section_header', 'icon': 'info', 'title': _('Basic Information')},
    {'type': 'field', 'icon': 'email', 'label': _('Email'), 'value': obj.email},
    {'type': 'fields_group', 'fields': [field1, field2]},
]

content_blocks = [
    {'type': 'section_header', 'icon': 'people', 'title': _('Team Members')},
    {'type': 'table', 'columns': [...], 'rows': [...], 'empty_message': _('No members')},
]
```

**Available Block Types:**
| Type | Props | Description |
|------|-------|-------------|
| `avatar_header` | `icon`, `avatar_url`, `avatar_initials`, `name`, `subtitle`, `badge` | Profile header with avatar |
| `field` | `icon`, `label`, `value`, `value_class`, `link` | Single info field |
| `fields_group` | `fields[]` | Group of fields |
| `section_header` | `icon`, `title`, `badge` | Section title |
| `divider` | `margin` | Horizontal line |
| `text_line` | `text`, `class`, `align` | Styled text |
| `table` | `columns`, `rows`, `empty_message` | Data table |
| `custom` | `template`, `data` | Custom template include |

---

## 4. Material Design 3 (MD3)

### Design Tokens (CSS Variables)

All styling uses CSS custom properties defined in `static/css/custom.css`:

```css
:root {
    /* Primary Colors - Gradient theme */
    --primary: #667eea;
    --primary-dark: #5568d3;
    --primary-light: #8b9ef7;

    /* Secondary Colors */
    --secondary: #764ba2;
    --secondary-dark: #5d3c82;
    --secondary-light: #9466c4;

    /* Status Colors */
    --success: #10b981;
    --danger: #ef4444;
    --warning: #f59e0b;
    --info: #3b82f6;

    /* Neutral Colors */
    --gray-50 through --gray-900

    /* Spacing */
    --border-radius: 8px;
    --border-radius-lg: 12px;

    /* Shadows */
    --shadow-sm, --shadow, --shadow-md, --shadow-lg
}
```

### Icons

Use Google Material Icons with consistent sizing:

```html
<span class="material-icons" style="font-size: 20px;">dashboard</span>
```

Common icons:
| Icon | Usage |
|------|-------|
| `dashboard` | Dashboard |
| `people` | Employees |
| `apartment` | Departments |
| `work` | Positions |
| `location_on` | Locations |
| `add` | Create action |
| `edit` | Edit action |
| `delete` | Delete action |
| `check_circle` | Active/Success |
| `cancel` | Inactive/Error |
| `info` | Information |

### Color Scheme

| Context | Background | Text | Badge Class |
|---------|------------|------|-------------|
| Active/Success | `bg-success` | White | `badge bg-success` |
| Inactive/Error | `bg-danger` | White | `badge bg-danger` |
| Warning | `bg-warning` | Dark | `badge bg-warning` |
| Info | `bg-info` | White | `badge bg-info` |
| Primary | Gradient | White | `btn-primary` |

### Button Styles

```html
<!-- Primary action (gradient) -->
<button class="btn btn-primary">
    <span class="material-icons me-1">save</span>
    Save
</button>

<!-- Secondary action -->
<a href="#" class="btn btn-outline-secondary">Cancel</a>

<!-- Danger action -->
<button class="btn btn-danger">Delete</button>
```

---

## 5. Template Conventions

### Critical Rule: Minimal HTML in Page Templates

**Page templates MUST contain minimal HTML.** All structures belong in components.

### Good Example (department_detail.html)
```django
{% extends "layouts/dashboard_layout.html" %}
{% load static i18n %}

{% block title %}{{ department.name }} - {% trans "Department" %}{% endblock %}

{% block dashboard_content %}
    {% include "core/components/detail_layout.html" with
        sidebar_blocks=sidebar_blocks
        content_blocks=content_blocks
        tabs=tabs
    %}
{% endblock dashboard_content %}
```

### Bad Example (DO NOT DO THIS)
```django
{# DO NOT write HTML structures in page templates #}
<div class="card border-0 shadow-sm">
    <div class="card-header bg-white">
        <h5>{{ title }}</h5>
    </div>
    <div class="card-body">
        <p>{{ description }}</p>
    </div>
</div>
```

### Template Type Patterns

#### List View Template
```django
{% extends "layouts/dashboard_layout.html" %}
{% load static i18n %}

{% block title %}{% trans "Items" %} - MedShift{% endblock %}

{% block dashboard_content %}
    {# Statistics #}
    {% if stats_cards %}
        {% include "core/components/stats_row.html" with stats_cards=stats_cards %}
    {% endif %}

    {# Filters #}
    {% if filters %}
        {% include "core/components/filter_bar.html" with filters=filters %}
    {% endif %}

    {# Data Table #}
    {% include "core/components/data_table.html" with columns=table_columns rows=table_rows empty_state=empty_state_config %}

    {# Pagination #}
    {% if is_paginated %}
        {% include "core/components/pagination.html" with page_obj=page_obj %}
    {% endif %}
{% endblock dashboard_content %}
```

#### Detail View Template
```django
{% extends "layouts/dashboard_layout.html" %}
{% load static i18n %}

{% block title %}{{ object.name }} - {% trans "Detail" %}{% endblock %}

{% block dashboard_content %}
    {% include "core/components/detail_layout.html" with
        sidebar_blocks=sidebar_blocks
        content_blocks=content_blocks
    %}
{% endblock dashboard_content %}
```

#### Form View Template
```django
{% extends "layouts/dashboard_layout.html" %}
{% load static i18n %}

{% block title %}{{ page_title }} - MedShift{% endblock %}

{% block dashboard_content %}
    {% include "core/components/form_container.html" with
        forms=forms
        sections=form_sections
        cancel_url=cancel_url
        submit_text=submit_text
    %}
{% endblock dashboard_content %}
```

#### Delete Confirmation Template
```django
{% extends "layouts/dashboard_layout.html" %}
{% load static i18n %}

{% block title %}{% trans "Delete" %} - MedShift{% endblock %}

{% block dashboard_content %}
    {% include "core/components/confirm_delete.html" with
        has_blocking_refs=has_blocking_refs
        blocking_refs=blocking_refs
        cancel_url=cancel_url
        confirm_text=_("Delete")
    %}
{% endblock dashboard_content %}
```

### Automatic Inclusions

The `dashboard_layout.html` automatically includes:
- **Breadcrumbs** when `breadcrumb_items` is in context
- **Page Header** when `page_title` is in context

**DO NOT manually include breadcrumbs or page_header in page templates.**

### Template Loading

Always load required template tags:
```django
{% load static i18n %}
```

---

## 6. View Conventions

### Mixin Order (Critical!)

Mixins MUST be ordered correctly for proper MRO (Method Resolution Order):

```python
class MyListView(
    AppSpecificMixin,        # 1. App-specific mixins
    FilterMixin,             # 2. Core filtering
    BreadcrumbMixin,         # 3. Breadcrumbs
    LoginRequiredMixin,      # 4. Django auth
    PermissionRequiredMixin, # 5. Django permissions
    BaseListView             # 6. Base class (MUST be last)
):
    pass
```

### ListView Pattern

```python
class ItemListView(
    ItemTableMixin,
    FilterMixin,
    BreadcrumbMixin,
    LoginRequiredMixin,
    PermissionRequiredMixin,
    BaseListView
):
    model = Item
    template_name = 'app/item_list.html'
    context_object_name = 'items'
    permission_required = 'app.view_item'
    filterset_class = ItemFilterSet

    def get_breadcrumbs(self):
        return [
            {'label': _('Dashboard'), 'url': reverse('dashboard:home')},
            {'label': _('Items'), 'url': None},
        ]

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related('related_model').order_by('name')

    def _produce_stats(self, queryset):
        """Compute statistics on filtered queryset."""
        total = queryset.count()
        active = queryset.filter(is_active=True).count()
        return [
            {'title': _('Total'), 'value': total, 'icon': 'list', 'bg_color': 'primary'},
            {'title': _('Active'), 'value': active, 'icon': 'check_circle', 'bg_color': 'success'},
        ]

    def get_statistics(self, queryset):
        """Cache statistics with params hash."""
        params_hash = make_params_hash(self.request.GET)
        key = make_key('stats', 'app', 'item_list', 'global', params_hash)
        return get_or_set_stats(key, lambda: self._produce_stats(queryset))

    def get_context_data(self, **kwargs):
        # IMPORTANT: Get full queryset BEFORE super() for statistics
        full_queryset = self.get_queryset()

        context = super().get_context_data(**kwargs)

        # Statistics on full filtered queryset (before pagination)
        context['stats_cards'] = self.get_statistics(full_queryset)

        # Table configuration from mixin
        context['table_columns'] = self.get_table_columns()
        context['table_rows'] = self.prepare_table_rows(context['items'])

        # Page header
        context['page_title'] = _('Items')
        context['header_actions'] = [
            {'label': _('Add Item'), 'icon': 'add', 'href': reverse('app:item_create'), 'style': 'primary'}
        ]

        return context
```

### DetailView Pattern

```python
class ItemDetailView(BreadcrumbMixin, LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Item
    template_name = 'app/item_detail.html'
    context_object_name = 'item'
    permission_required = 'app.view_item'

    def get_breadcrumbs(self):
        return [
            {'label': _('Dashboard'), 'url': reverse('dashboard:home')},
            {'label': _('Items'), 'url': reverse('app:item_list')},
            {'label': self.object.name, 'url': None},
        ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        item = self.object

        # Status badge
        status_badge = {
            'text': _('Active') if item.is_active else _('Inactive'),
            'color': 'success' if item.is_active else 'danger'
        }

        # Sidebar blocks
        context['sidebar_blocks'] = [
            {'type': 'avatar_header', 'icon': 'inventory', 'name': item.name, 'badge': status_badge},
            {'type': 'divider'},
            {'type': 'section_header', 'icon': 'info', 'title': _('Details')},
            {'type': 'field', 'icon': 'code', 'label': _('Code'), 'value': item.code},
        ]

        # Content blocks
        context['content_blocks'] = [
            {'type': 'section_header', 'icon': 'description', 'title': _('Description')},
            {'type': 'text_line', 'text': item.description or _('No description')},
        ]

        # Page header
        context['page_title'] = item.name
        context['header_actions'] = [
            {'label': _('Edit'), 'icon': 'edit', 'href': reverse('app:item_update', kwargs={'pk': item.pk}), 'style': 'primary'},
            {'label': _('Delete'), 'icon': 'delete', 'href': reverse('app:item_delete', kwargs={'pk': item.pk}), 'style': 'danger'},
        ]

        return context
```

### CreateView/UpdateView Pattern

```python
class ItemFormMixin:
    """Shared form configuration for create/update."""

    def get_form_sections(self, form):
        return [
            {
                'title': _('Basic Information'),
                'icon': 'info',
                'fields': [
                    {'field': form['name'], 'col_class': 'col-md-6'},
                    {
                        'field': form['code'],
                        'col_class': 'col-md-6',
                        'has_toggle': True,  # For is_active toggle
                        'toggle_field': form['is_active'],
                    },
                    {'field': form['description'], 'col_class': 'col-12'},
                ]
            }
        ]


class ItemCreateView(ItemFormMixin, BreadcrumbMixin, LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Item
    form_class = ItemForm
    template_name = 'app/item_form.html'
    permission_required = 'app.add_item'
    success_url = reverse_lazy('app:item_list')

    def get_breadcrumbs(self):
        return [
            {'label': _('Dashboard'), 'url': reverse('dashboard:home')},
            {'label': _('Items'), 'url': reverse('app:item_list')},
            {'label': _('Add Item'), 'url': None},
        ]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = _('Add Item')
        context['forms'] = [context['form']]
        context['form_sections'] = self.get_form_sections(context['form'])
        context['cancel_url'] = reverse('app:item_list')
        context['submit_text'] = _('Create Item')
        return context
```

### DeleteView Pattern (with Protection)

```python
class ItemDeleteView(BreadcrumbMixin, LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Item
    template_name = 'app/item_confirm_delete.html'
    permission_required = 'app.delete_item'
    success_url = reverse_lazy('app:item_list')

    def get_breadcrumbs(self):
        return [
            {'label': _('Dashboard'), 'url': reverse('dashboard:home')},
            {'label': _('Items'), 'url': reverse('app:item_list')},
            {'label': self.object.name, 'url': reverse('app:item_detail', kwargs={'pk': self.object.pk})},
            {'label': _('Delete'), 'url': None},
        ]

    def get_blocking_references(self):
        """Check for PROTECT foreign key references."""
        blocking = []

        # Check for related active records
        related_count = self.object.related_items.filter(is_active=True).count()
        if related_count > 0:
            blocking.append({
                'type': 'active_related',
                'count': related_count,
                'message': _('%(count)d active related item(s)') % {'count': related_count}
            })

        return blocking

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        blocking_refs = self.get_blocking_references()

        context['has_blocking_refs'] = len(blocking_refs) > 0
        context['blocking_refs'] = blocking_refs
        context['cancel_url'] = reverse('app:item_detail', kwargs={'pk': self.object.pk})
        context['page_title'] = _('Delete Item')

        if context['has_blocking_refs']:
            context['blocking_message'] = _('Cannot delete. Resolve blocking issues first.')

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        blocking_refs = self.get_blocking_references()

        if blocking_refs:
            messages.error(request, _('Cannot delete: blocking references exist.'))
            return redirect('app:item_detail', pk=self.object.pk)

        return super().post(request, *args, **kwargs)
```

---

## 7. Model Conventions

### Base Model Inheritance

All models MUST inherit from `TimeStampedModel`:

```python
from apps.core.models import TimeStampedModel

class Item(TimeStampedModel):
    """Item model with automatic timestamps."""

    name = models.CharField(_('name'), max_length=100)
    code = models.CharField(_('code'), max_length=20, unique=True)
    is_active = models.BooleanField(_('active'), default=True)

    class Meta:
        verbose_name = _('item')
        verbose_name_plural = _('items')
        ordering = ['name']
        indexes = [
            models.Index(fields=['code']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('app:item_detail', kwargs={'pk': self.pk})
```

### Model Checklist

- [ ] Inherit from `TimeStampedModel`
- [ ] Add `verbose_name` and `verbose_name_plural` (translated)
- [ ] Add `ordering` in Meta
- [ ] Add indexes for filtered/joined fields
- [ ] Implement `__str__()`
- [ ] Implement `get_absolute_url()` for detail views
- [ ] Use `settings.AUTH_USER_MODEL` for User ForeignKey
- [ ] Add `related_name` for all ForeignKeys

### Foreign Key Patterns

| Pattern | When to Use | Example |
|---------|-------------|---------|
| `PROTECT` | Critical relationships | `Department`, `Position` |
| `CASCADE` | Dependent objects | `EmployeeDocument` |
| `SET_NULL` | Optional relationships | `manager` field |

```python
# PROTECT - requires get_blocking_references() in DeleteView
department = models.ForeignKey(
    Department,
    on_delete=models.PROTECT,
    related_name='employees',
    verbose_name=_('department')
)

# CASCADE - auto-deletes when parent deleted
employee = models.ForeignKey(
    Employee,
    on_delete=models.CASCADE,
    related_name='documents',
    verbose_name=_('employee')
)

# SET_NULL - optional relationship
manager = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.SET_NULL,
    null=True,
    blank=True,
    related_name='managed_departments',
    verbose_name=_('manager')
)
```

---

## 8. Form Conventions

### ModelForm Pattern

```python
from django import forms
from django.utils.translation import gettext_lazy as _

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['name', 'code', 'description', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'
```

### Form Sections Structure

Views provide form sections for `form_container.html`:

```python
def get_form_sections(self, form):
    return [
        {
            'title': _('Basic Information'),
            'icon': 'info',
            'fields': [
                {'field': form['name'], 'col_class': 'col-md-6'},
                {
                    'field': form['code'],
                    'col_class': 'col-md-6',
                    'has_toggle': True,          # Show Active/Inactive toggle
                    'toggle_field': form['is_active'],
                },
            ]
        },
        {
            'title': _('Additional Details'),
            'icon': 'description',
            'fields': [
                {'field': form['description'], 'col_class': 'col-12'},
            ]
        }
    ]
```

### Active/Inactive Toggle

Models with `is_active` field MUST use toggle buttons instead of checkboxes:

```python
# In form section definition
{
    'field': form['code'],
    'col_class': 'col-md-6',
    'has_toggle': True,
    'toggle_field': form['is_active'],
}
```

---

## 9. Filter Conventions

### FilterSet Definition

```python
# apps/myapp/filters.py
from apps.core.filters import FilterSet, TextFilter, ChoiceFilter, BooleanFilter
from django.utils.translation import gettext_lazy as _

class ItemFilterSet(FilterSet):
    search = TextFilter(
        field_name='name',
        label=_('Search'),
        placeholder=_('Search by name...'),
        search_fields=['name', 'code', 'description']  # Multi-field search
    )

    category = ChoiceFilter(
        field_name='category',
        label=_('Category'),
        queryset=Category.objects.filter(is_active=True),
        empty_label=_('All Categories')
    )

    is_active = BooleanFilter(
        field_name='is_active',
        label=_('Status'),
        as_buttons=True,
        true_label=_('Active'),
        false_label=_('Inactive')
    )
```

### Filter Types

| Filter | Usage | Props |
|--------|-------|-------|
| `TextFilter` | Text search | `search_fields`, `placeholder` |
| `ChoiceFilter` | Dropdowns | `queryset` or `choices`, `empty_label` |
| `BooleanFilter` | Active/Inactive | `as_buttons`, `true_label`, `false_label` |
| `DateFilter` | Date inputs | `lookup` (gte, lte, exact) |
| `NumberFilter` | Numeric inputs | `min_value`, `max_value` |

### Using in Views

```python
class ItemListView(FilterMixin, BaseListView):
    filterset_class = ItemFilterSet

    # FilterMixin automatically:
    # - Creates filterset instance
    # - Applies filters to queryset
    # - Adds 'filters' to context
    # - Adds 'has_active_filters' to context
```

---

## 10. CSS Conventions

### File Location

All custom CSS goes in `static/css/custom.css`.

**DO NOT add inline styles in templates** (except for icon sizing).

### CSS Structure

```css
/* ============================================
   Section Name
   ============================================ */

.component-name {
    /* Use CSS variables */
    background-color: var(--primary);
    border-radius: var(--border-radius);
    box-shadow: var(--shadow-md);
}
```

### Class Naming

- Use Bootstrap utility classes when possible
- Create component-specific classes for complex styling
- Prefix custom classes with component context

```css
/* Good */
.auth-form-container { }
.sidebar-heading { }

/* Bad - too generic */
.container { }
.heading { }
```

### Responsive Breakpoints

Follow Bootstrap breakpoints:
- `sm`: 576px
- `md`: 768px
- `lg`: 992px
- `xl`: 1200px

```css
@media (max-width: 768px) {
    .sidebar-wrapper {
        margin-left: -250px;
    }
}
```

---

## 11. JavaScript Conventions

### File Location

- Global scripts: `static/js/`
- Component scripts: Inline in component (minimal)

### Patterns

Prefer vanilla JavaScript over jQuery:

```javascript
// Good - vanilla JS
document.getElementById('sidebarToggle').addEventListener('click', function() {
    document.getElementById('sidebar-wrapper').classList.toggle('show');
});

// Avoid - jQuery (unless already loaded)
$('#sidebarToggle').click(function() { });
```

### AJAX Patterns

Use fetch API for AJAX requests:

```javascript
fetch(url, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken')
    },
    body: JSON.stringify(data)
})
.then(response => response.json())
.then(data => {
    // Handle success
})
.catch(error => {
    console.error('Error:', error);
});
```

---

## 12. Internationalization

### Supported Languages

| Code | Language | Usage |
|------|----------|-------|
| `en` | English | Default |
| `fr` | Français | Swiss French |
| `de` | Deutsch | Swiss German |
| `it` | Italiano | Swiss Italian |
| `es` | Español | Spanish |

### Python Strings

```python
from django.utils.translation import gettext_lazy as _

# Model fields
verbose_name = _('employee')
help_text = _('Enter the employee name')

# Views
messages.success(request, _('Employee created successfully'))

# Form labels
label = _('First Name')
```

### Template Strings

```django
{% load i18n %}

{# Simple translation #}
<h1>{% trans "Dashboard" %}</h1>

{# With variables #}
{% blocktrans with name=object.name %}
    Welcome, {{ name }}!
{% endblocktrans %}
```

### Translation Workflow

```bash
# 1. Extract strings
python manage.py makemessages -l fr -l de -l it -l es

# 2. Apply translations (using script)
python3 translate_basic.py

# 3. Compile messages
python manage.py compilemessages
```

### Consistency Rules

- Use ONE translation per term (not "Phone" in one place and "Telephone" in another)
- Translate ALL user-facing text
- Keep translations short for UI elements

---

## 13. File Organization

### Templates Location

```
templates/
├── base.html                    # Root template
├── layouts/                     # Page layouts
├── core/components/             # Reusable components
│   ├── blocks/                  # Atomic components
│   └── *.html                   # Molecules/Organisms
├── includes/                    # Partials (messages, etc.)
└── registration/                # Auth templates

apps/myapp/templates/myapp/      # App-specific pages
├── item_list.html
├── item_detail.html
├── item_form.html
└── item_confirm_delete.html
```

### Static Files Location

```
static/
├── css/
│   └── custom.css              # Project CSS
├── js/
│   └── *.js                    # Project JS
├── images/
│   └── *.png/svg               # Static images
└── docs/
    └── *.pdf                   # Documentation PDFs
```

### App Structure

```
apps/myapp/
├── __init__.py
├── admin.py
├── apps.py
├── filters.py                  # FilterSet classes
├── forms.py                    # ModelForms
├── mixins.py                   # View/Table mixins
├── models.py                   # Data models
├── urls.py                     # URL routing
├── views.py                    # View classes
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_views.py
│   └── test_forms.py
└── templates/myapp/            # App templates
    └── *.html
```

---

## Quick Reference Checklist

### Creating a New Feature

- [ ] Create model in `models.py` (inherit TimeStampedModel)
- [ ] Create form in `forms.py`
- [ ] Create filter in `filters.py`
- [ ] Create views in `views.py` (follow mixin order)
- [ ] Create minimal templates (use components)
- [ ] Add URLs in `urls.py`
- [ ] Add translations (`makemessages`, `compilemessages`)
- [ ] Write tests

### Template Checklist

- [ ] Extends `dashboard_layout.html`
- [ ] Loads `static` and `i18n`
- [ ] Uses components (no raw HTML structures)
- [ ] All strings translated with `{% trans %}` or `{% blocktrans %}`
- [ ] No breadcrumbs/page_header include (auto-included)

### View Checklist

- [ ] Correct mixin order
- [ ] `permission_required` set
- [ ] `get_breadcrumbs()` implemented
- [ ] `get_context_data()` provides all required context
- [ ] QuerySet optimized with `select_related()`/`prefetch_related()`

---

*Last Updated: December 2024*
*Version: 1.0*
