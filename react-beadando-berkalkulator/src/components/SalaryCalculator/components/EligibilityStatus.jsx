import PropTypes from "prop-types"; 
import { Switch, Box } from "@chakra-ui/react";

const EligibilityStatus = ({ onSubmit }) => {
  const handleCheckboxChange = (e) => {
    const isChecked = e.target.checked;
    onSubmit(isChecked); // Elküldi az onSubmit függvénynek az aktuális checkbox állapotát
  };

  return (
    <Box mt={4} mb={4}>
      <Switch onChange={handleCheckboxChange} size="sm" mr={2}>25 éven aluliak SZJA kedvezménye</Switch>
    </Box>
  );
};

EligibilityStatus.propTypes = {
  onSubmit: PropTypes.func.isRequired,
};

export default EligibilityStatus;
