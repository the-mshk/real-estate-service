export interface RealEstateFormValues {
  name: string;
  address: string;
  floor: number | '';
  totalFloors: number | '';
  square: number | '';
  livingSquare: number | '';
  kitchenSquare: number | '';
}

export const initialFormValues: RealEstateFormValues = {
  name: '',
  address: '',
  floor: '',
  totalFloors: '',
  square: '',
  livingSquare: '',
  kitchenSquare: '',
};
