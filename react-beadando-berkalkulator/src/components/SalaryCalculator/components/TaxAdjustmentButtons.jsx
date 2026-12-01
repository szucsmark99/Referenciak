import { Box, ButtonGroup, Button } from '@chakra-ui/react';
import PropTypes from 'prop-types';

const TaxAdjustmentButtons = ({ onAdjustment }) => {
  return (
    <Box mt={4}>
      <ButtonGroup>
        <Button onClick={() => onAdjustment(-5)}>-5%</Button>
        <Button onClick={() => onAdjustment(-1)}>-1%</Button>
        <Button onClick={() => onAdjustment(1)}>+1%</Button>
        <Button onClick={() => onAdjustment(5)}>+5%</Button>
      </ButtonGroup>
    </Box>
  );
};

TaxAdjustmentButtons.propTypes = {
  onAdjustment: PropTypes.func.isRequired,
};

export default TaxAdjustmentButtons;