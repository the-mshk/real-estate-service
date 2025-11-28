import * as Yup from 'yup';

declare module 'yup' {
  interface NumberSchema {
    moreThanSumOfFields(fields: string[], message?: string): this;
  }
}

Yup.addMethod<Yup.NumberSchema>(
  Yup.number,
  'moreThanSumOfFields',
  function (fields: string[], message?: string) {
    return this.test('moreThanSumOfFields', '', function (value) {
      const { path, createError, parent } = this;

      const sum = fields.reduce((acc, fieldName) => {
        const fieldValue = parent[fieldName];
        return acc + (typeof fieldValue === 'number' ? fieldValue : 0);
      }, 0);

      if (value !== undefined && value <= sum) {
        return createError({
          path,
          message:
            message ||
            'Общая площадь должна быть больше суммы жилой площади и площади кухни',
        });
      }

      return true;
    });
  }
);

export {};
