import { ChakraProvider, Container, Heading } from "@chakra-ui/react";
import HouseholdSalaryCalculator from "./components/HouseholdSalaryCalculator";

function App() {
  return (
    <ChakraProvider>
      <Container maxW="container.xl">
        <Heading as="h1" size="xl" my={8}>
          Bérkalkulátor alkalmazás
        </Heading>
        <HouseholdSalaryCalculator />
      </Container>
    </ChakraProvider>
  );
}

export default App;
