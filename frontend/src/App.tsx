import { ChakraProvider, extendTheme } from '@chakra-ui/react';
import { RealEstateForm } from './components/RealEstateForm';
import { setupYupLocale } from './i18n/validationMessages';

setupYupLocale();

const theme = extendTheme({
  colors: {
    brand: {
      50: '#e3f2fd',
      100: '#bbdefb',
      500: '#2196f3',
      600: '#1e88e5',
      700: '#1976d2',
    },
  },
});

function App() {
  return (
    <ChakraProvider theme={theme}>
      <RealEstateForm />
    </ChakraProvider>
  );
}

export default App;
