import { useState, useEffect, useCallback } from "react";
import {
  Switch,
  Box,
  Button,
  FormControl,
  FormLabel,
  Input,
  Stack,
} from "@chakra-ui/react";
import PropTypes from "prop-types";


const FamilyDisconts = ({ handleFamilyDiscountChange }) => {
    const [dependents, setDependents] = useState(0); // Eltartottak száma
    const [eligibleDependents, setEligibleDependents] = useState(0); // Kedvezményezett eltartottak száma
    const [familyDiscountEnabled, setFamilyDiscountEnabled] = useState(false); // Családi kedvezmény engedélyezve
  
    const handleIncrement = () => {
      if (eligibleDependents < 3) {
        setEligibleDependents(eligibleDependents + 1);
      }
    };
  
    const handleDecrement = () => {
      if (eligibleDependents > 0) {
        setEligibleDependents(eligibleDependents - 1);
      }
    };

    const handleIncrementDependents = () => {
      if (dependents < 3) {
        setDependents(dependents + 1);
      }
    };
  
    const handleDecrementDependents = () => {
      if (dependents > 0) {
        setDependents(dependents - 1);
      }
    };
  
    // Adókedvezmény kiszámítása
    const calculateTaxDeduction = useCallback(() => {
      if(!familyDiscountEnabled){
        return 0;
      }

      if (eligibleDependents === 1) {
        return 10000 * dependents;
      } else if (eligibleDependents === 2) {
        return 20000 * dependents;
      } else if (eligibleDependents >= 3) {
        return 33000 * dependents;
      } else {
        return 0;
      }
    }, [dependents, eligibleDependents, familyDiscountEnabled]);

    useEffect(() => {
      const taxDeduction = calculateTaxDeduction();
      handleFamilyDiscountChange(taxDeduction);
    }, [dependents, eligibleDependents, handleFamilyDiscountChange, calculateTaxDeduction]);
  
    return (
      <Box mt={2}>
        <Switch
              id="familyDiscountSwitch"
              isChecked={familyDiscountEnabled}
              onChange={(e) => setFamilyDiscountEnabled(e.target.checked)}
              size="sm" mr={2}> Családi kedvezmény</Switch>
          {familyDiscountEnabled && (
            <Stack spacing={4}>
  
          <FormControl size="sm" width="100%" p={2} display="flex" alignItems="center">
              <Box display="flex" alignItems="center">
                <Button size="xs" onClick={handleDecrementDependents} rounded="full" marginRight={1} border="2px solid #CBD5E0">-</Button>
                <Input size="xs" value={dependents} readOnly width="30px" textAlign="center" marginRight={1} border={""}/>
                <Button size="xs" onClick={handleIncrementDependents} rounded="full" marginRight={1} border="2px solid #CBD5E0">+</Button>
                <FormLabel fontSize="xs" marginBottom={0} flex="1">Eltartott, ebből kedvezményezett</FormLabel>
              </Box>
              <Box display="flex" alignItems="center">
                <Button size="xs" onClick={handleDecrement} rounded="full" marginRight={1} border="2px solid #CBD5E0">-</Button>
                <Input size="xs" value={eligibleDependents} readOnly width="30px" textAlign="center" marginRight={1} border={""}/>
                <Button size="xs" onClick={handleIncrement} rounded="full" border="2px solid #CBD5E0">+</Button>
              </Box>
            </FormControl>
            </Stack>
          )}
      </Box>
    );
  };


FamilyDisconts.propTypes = {
  handleFamilyDiscountChange: PropTypes.func.isRequired,
};

export default FamilyDisconts;
