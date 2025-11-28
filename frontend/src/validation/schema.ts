import * as Yup from 'yup';
import './customRules';

export const realEstateSchema = Yup.object({
  name: Yup.string().required(),
  address: Yup.string().required(),

  totalFloors: Yup.number()
    .required()
    .min(-3)
    .max(200)
    .integer(),

  floor: Yup.number()
    .required()
    .min(-1)
    .integer()
    .when('totalFloors', {
      is: (totalFloors: number) => totalFloors !== undefined && totalFloors !== null,
      then: (schema) =>
        schema.test(
          'floor-less-than-total',
          'Этаж не может быть больше количества этажей в доме',
          function (value) {
            const { totalFloors } = this.parent;
            if (value === undefined || totalFloors === undefined) return true;
            return value <= totalFloors;
          }
        ),
    }),

  square: Yup.number()
    .required()
    .min(0)
    .max(400)
    .integer()
    .moreThanSumOfFields(
      ['livingSquare', 'kitchenSquare'],
      'Общая площадь должна быть больше суммы жилой площади и площади кухни'
    ),

  livingSquare: Yup.number()
    .required()
    .min(0)
    .integer(),

  kitchenSquare: Yup.number()
    .required()
    .min(0)
    .integer(),
});

export type RealEstateSchemaType = Yup.InferType<typeof realEstateSchema>;
