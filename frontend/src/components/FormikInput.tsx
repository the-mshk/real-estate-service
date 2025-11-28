import React from 'react';
import {
  FormControl,
  FormLabel,
  Input,
  FormErrorMessage,
} from '@chakra-ui/react';
import { useFormikField } from '../hooks/useFormikField';

interface FormikInputProps {
  name: string;
  label: string;
  placeholder?: string;
  type?: string;
}

export const FormikInput: React.FC<FormikInputProps> = ({
  name,
  label,
  placeholder,
  type = 'text',
}) => {
  const field = useFormikField<string>(name);

  return (
    <FormControl isInvalid={!!field.error} mb={4}>
      <FormLabel htmlFor={name}>{label}</FormLabel>
      <Input
        id={name}
        name={field.name}
        type={type}
        value={field.value}
        onChange={field.onChange}
        onBlur={field.onBlur}
        placeholder={placeholder}
      />
      {field.error && <FormErrorMessage>{field.error}</FormErrorMessage>}
    </FormControl>
  );
};
