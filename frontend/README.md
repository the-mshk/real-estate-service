# Frontend - Форма объявления о недвижимости

React приложение с формой создания объявления о недвижимости.

## 🎯 Реализованные задачи

### Задача 1: Автоматическая привязка к Formik

Создан хук `useFormikField`, который автоматически подключает любой компонент к Formik контексту.

**Пример использования**:
```tsx
// Старый способ (много кода)
<Field name="email">
  {({ field, meta }) => (
    <Input
      {...field}
      isInvalid={meta.touched && !!meta.error}
    />
  )}
</Field>

// Новый способ (минимум кода)
const FormikInput = ({ name, label }) => {
  const field = useFormikField(name);
  return <Input {...field} label={label} />;
};
```

### Задача 2: Форма с валидацией

- Все поля из технического задания
- Валидация через Yup
- Глобальные сообщения об ошибках
- Кастомное правило `moreThanSumOfFields`

## 🚀 Запуск

```bash
# Установка зависимостей
npm install

# Запуск dev-сервера
npm run dev

# Сборка для production
npm run build

# Предпросмотр production сборки
npm run preview
```

## 📦 Основные зависимости

- `react` - UI библиотека
- `formik` - управление формами
- `yup` - валидация
- `@chakra-ui/react` - UI компоненты
- `typescript` - типобезопасность

## 📁 Структура

```
src/
├── components/          # React компоненты
│   ├── FormikRadio.tsx       # Radio с автоматической привязкой
│   ├── FormikCheckbox.tsx    # Checkbox с автоматической привязкой
│   ├── FormikInput.tsx       # Text Input
│   ├── FormikNumberInput.tsx # Number Input
│   └── RealEstateForm.tsx    # Главная форма
├── hooks/
│   └── useFormikField.ts     # Решение задачи 1
├── validation/
│   ├── schema.ts             # Yup схема
│   └── customRules.ts        # Кастомное правило moreThanSumOfFields
├── i18n/
│   └── validationMessages.ts # Глобальные сообщения
├── types/
│   └── RealEstateForm.ts     # TypeScript типы
├── App.tsx
└── main.tsx
```

## 🎨 Особенности реализации

### 1. Минимальный код для новых полей

Добавление нового поля требует всего одну строку:
```tsx
<FormikInput name="newField" label="Новое поле" />
```

### 2. Глобальные сообщения об ошибках

Настроены один раз в `setupYupLocale()`, работают для всех схем валидации.

### 3. TypeScript типобезопасность

Все компоненты типизированы, IDE подсказывает доступные props.

### 4. Кастомное правило валидации

```typescript
square: Yup.number()
  .moreThanSumOfFields(['livingSquare', 'kitchenSquare'])
```

Проверяет, что общая площадь больше суммы жилой площади и площади кухни.
