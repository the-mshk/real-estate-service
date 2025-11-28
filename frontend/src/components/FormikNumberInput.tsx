import React from 'react';
import {
  FormControl,
  FormLabel,
  Input,
  FormErrorMessage,
} from '@chakra-ui/react';
import { useFormikField } from '../hooks/useFormikField';

interface FormikNumberInputProps {
  name: string;
  label: string;
  placeholder?: string;
}

export const FormikNumberInput: React.FC<FormikNumberInputProps> = ({
  name,
  label,
  placeholder,
}) => {
  const field = useFormikField<number | ''>(name);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    if (value === '') {
      field.setValue('' as any);
    } else {
      const num = parseInt(value, 10);
      if (!isNaN(num)) {
        field.setValue(num as any);
      }
    }
  };

  return (
    <FormControl isInvalid={!!field.error} mb={4}>
      <FormLabel htmlFor={name}>{label}</FormLabel>
      <Input
        id={name}
        type="number"
        name={field.name}
        value={field.value === '' ? '' : field.value}
        onChange={handleChange}
        onBlur={field.onBlur}
        placeholder={placeholder}
      />
      {field.error && <FormErrorMessage>{field.error}</FormErrorMessage>}
    </FormControl>
  );
};
