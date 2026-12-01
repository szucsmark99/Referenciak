import PropTypes from "prop-types"; 
import { Box, FormControl, FormLabel, NumberInput, NumberInputField } from "@chakra-ui/react";

const DependentInput = ({ label, ...rest }) => {
  return (
    <Box mt={4}>
      <FormControl>
        <FormLabel>{label}</FormLabel>
        <NumberInput {...rest}>
          <NumberInputField />
        </NumberInput>
      </FormControl>
    </Box>
  );
};

DependentInput.propTypes = {
  label: PropTypes.string.isRequired, 
};

export default DependentInput;