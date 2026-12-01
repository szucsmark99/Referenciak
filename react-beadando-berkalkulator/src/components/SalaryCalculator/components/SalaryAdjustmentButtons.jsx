import PropTypes from 'prop-types';
import { ButtonGroup, Button } from "@chakra-ui/react";

const SalaryAdjustmentButtons = ({ onAdjustment }) => {
  const handleAdjustment = (value) => {
    onAdjustment(value);
  };

  return (
    <ButtonGroup spacing={5} ml={32} >
      <Button colorScheme='blue' onClick={() => handleAdjustment(-5/100)}  sx={{ backgroundColor: "rgb(162,164,171)",textColor : "white"}}>-5%</Button>
      <Button colorScheme='blue' onClick={() => handleAdjustment(-1/100)} sx={{ backgroundColor: "rgb(162,164,171)",textColor : "white"}}>-1%</Button>
      <Button colorScheme='blue' onClick={() => handleAdjustment(1/100)} sx={{ backgroundColor: "rgb(162,164,171)",textColor : "white"}}>+1%</Button>
      <Button colorScheme='blue' onClick={() => handleAdjustment(5/100)} sx={{ backgroundColor: "rgb(162,164,171)",textColor : "white"}}>+5%</Button>
    </ButtonGroup>
  );
};

SalaryAdjustmentButtons.propTypes = {
    onAdjustment: PropTypes.func.isRequired,
  };

export default SalaryAdjustmentButtons;
