import { useField } from 'formik';

export const useFormikField = <T = any>(name: string) => {
  const [field, meta, helpers] = useField<T>(name);

  return {
    value: field.value,
    onChange: field.onChange,
    onBlur: field.onBlur,
    name: field.name,
    error: meta.touched && meta.error ? meta.error : undefined,
    touched: meta.touched,
    setValue: helpers.setValue,
    setTouched: helpers.setTouched,
    setError: helpers.setError,
  };
};
