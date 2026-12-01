import PropTypes from "prop-types";
import { FormLabel, Box, NumberInput, NumberInputField } from '@chakra-ui/react';

const BruttoIncomeInput = ({ grossSalary, handleGrossSalaryChange }) => {
  return (
    <Box mt={0} mb={0}>
      <FormLabel>Bruttó bér</FormLabel>
      <NumberInput
        value={grossSalary}
        onChange={handleGrossSalaryChange}
        size="md"
        min={0}
        max={9999999}
        precision={0} // Csak egész számokat engedélyez
      >
        <NumberInputField
          placeholder="Bruttó bér"
          sx={{
            backgroundColor: "white",
            border: "2px solid #CBD5E0",
            borderRadius: "md",
            boxShadow: "md",
          }}
        />
      </NumberInput>
    </Box>
  );
};

BruttoIncomeInput.propTypes = {
    grossSalary: PropTypes.number.isRequired,
    handleGrossSalaryChange : PropTypes.func.isRequired
  };

export default BruttoIncomeInput;
