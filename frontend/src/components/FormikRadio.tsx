import React from 'react';
import { Radio as ChakraRadio, FormControl, FormErrorMessage } from '@chakra-ui/react';
import { useFormikField } from '../hooks/useFormikField';

interface FormikRadioProps {
  name: string;
  value: string;
  label: string;
}

export const FormikRadio: React.FC<FormikRadioProps> = ({ name, value, label }) => {
  const field = useFormikField<string>(name);

  return (
    <FormControl isInvalid={!!field.error}>
      <ChakraRadio
        name={field.name}
        value={value}
        isChecked={field.value === value}
        onChange={field.onChange}
        onBlur={field.onBlur}
      >
        {label}
      </ChakraRadio>
      {field.error && <FormErrorMessage>{field.error}</FormErrorMessage>}
    </FormControl>
  );
};
