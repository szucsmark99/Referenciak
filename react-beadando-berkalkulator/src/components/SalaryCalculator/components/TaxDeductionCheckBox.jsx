import { Switch, FormControl } from "@chakra-ui/react";
import PropTypes from "prop-types";

const TaxDeduction = ({ taxDeductionChecked, handleTaxDeductionChange }) => {
  return (
    <FormControl display="flex" alignItems="center" mt={4}>
      <Switch onChange={handleTaxDeductionChange} isChecked={taxDeductionChecked} size="sm" mr={2}>
        Személyi adókedvezmény
      </Switch>
    </FormControl>
  );
};

TaxDeduction.propTypes = {
  taxDeductionChecked: PropTypes.bool.isRequired,
  handleTaxDeductionChange: PropTypes.func.isRequired,
};

export default TaxDeduction;
 