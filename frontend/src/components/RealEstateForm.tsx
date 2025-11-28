import React from 'react';
import { Formik, Form } from 'formik';
import {
  Box,
  Button,
  Container,
  Heading,
  VStack,
  Grid,
  GridItem,
  useToast,
} from '@chakra-ui/react';
import { realEstateSchema } from '../validation/schema';
import { initialFormValues, RealEstateFormValues } from '../types/RealEstateForm';
import { FormikInput } from './FormikInput';
import { FormikNumberInput } from './FormikNumberInput';

export const RealEstateForm: React.FC = () => {
  const toast = useToast();

  const handleSubmit = (values: RealEstateFormValues) => {
    toast({
      title: 'Форма успешно отправлена!',
      description: 'Данные объявления сохранены.',
      status: 'success',
      duration: 5000,
      isClosable: true,
    });
  };

  return (
    <Container maxW="container.md" py={8}>
      <Box bg="white" p={8} borderRadius="lg" boxShadow="lg">
        <Heading as="h1" size="xl" mb={6} textAlign="center">
          Создать объявление о недвижимости
        </Heading>

        <Formik
          initialValues={initialFormValues}
          validationSchema={realEstateSchema}
          onSubmit={handleSubmit}
          validateOnChange={true}
          validateOnBlur={true}
        >
          {({ isSubmitting, isValid }) => (
            <Form>
              <VStack spacing={4} align="stretch">
                <FormikInput
                  name="name"
                  label="Название объекта"
                  placeholder="Например: Просторная квартира в центре"
                />

                <FormikInput
                  name="address"
                  label="Адрес"
                  placeholder="Например: г. Москва, ул. Ленина, д. 1"
                />

                <Grid templateColumns="repeat(2, 1fr)" gap={4}>
                  <GridItem>
                    <FormikNumberInput
                      name="totalFloors"
                      label="Количество этажей в доме"
                      placeholder="От -3 до 200"
                    />
                  </GridItem>
                  <GridItem>
                    <FormikNumberInput
                      name="floor"
                      label="Этаж"
                      placeholder="От -1"
                    />
                  </GridItem>
                </Grid>

                <Heading as="h3" size="md" mt={2}>
                  Площадь помещения
                </Heading>

                <FormikNumberInput
                  name="square"
                  label="Общая площадь (м²)"
                  placeholder="От 0 до 400"
                />

                <Grid templateColumns="repeat(2, 1fr)" gap={4}>
                  <GridItem>
                    <FormikNumberInput
                      name="livingSquare"
                      label="Жилая площадь (м²)"
                      placeholder="От 0"
                    />
                  </GridItem>
                  <GridItem>
                    <FormikNumberInput
                      name="kitchenSquare"
                      label="Площадь кухни (м²)"
                      placeholder="От 0"
                    />
                  </GridItem>
                </Grid>

                <Button
                  type="submit"
                  colorScheme="blue"
                  size="lg"
                  width="100%"
                  mt={6}
                  isLoading={isSubmitting}
                >
                  Создать объявление
                </Button>
              </VStack>
            </Form>
          )}
        </Formik>
      </Box>
    </Container>
  );
};
