import React from 'react';
import { Checkbox as ChakraCheckbox, FormControl, FormErrorMessage } from '@chakra-ui/react';
import { useFormikField } from '../hooks/useFormikField';

interface FormikCheckboxProps {
  name: string;
  label: string;
}

export const FormikCheckbox: React.FC<FormikCheckboxProps> = ({ name, label }) => {
  const field = useFormikField<boolean>(name);

  return (
    <FormControl isInvalid={!!field.error}>
      <ChakraCheckbox
        name={field.name}
        isChecked={!!field.value}
        onChange={field.onChange}
        onBlur={field.onBlur}
      >
        {label}
      </ChakraCheckbox>
      {field.error && <FormErrorMessage>{field.error}</FormErrorMessage>}
    </FormControl>
  );
};
