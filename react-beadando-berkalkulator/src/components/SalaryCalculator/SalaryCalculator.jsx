import { useState, useCallback, useEffect } from "react";
import PropTypes from "prop-types";
import { Box, Heading, Text } from "@chakra-ui/react";
import EligibilityStatus from "./components/EligibilityStatus";
import SalaryAdjustmentButtons from "./components/SalaryAdjustmentButtons";
import SliderInput from "./components/SliderInput";
import MarriageStatusInput from "./components/MarriageStatusInput";
import TaxDeduction from "./components/TaxDeductionCheckBox";
import FamilyDiscounts from "./components/FamilyDisconts";
import FamilyMemberName from "./components/FamilyMemberName";
import BruttoIncomeInput from "./components/BruttoIncomeInput";


const calculateTaxExemption = (isEligible, grossSalary) => {
  if (isEligible) {
    if(grossSalary <= 499952){
      return grossSalary*(0.15);
    }
    else{
      const taxOnThreshold = 499952 * 0.15;
      return taxOnThreshold;

    }


  } else {
    return 0;
  }
};


const SalaryCalculator = ({ name, onNameChange, onNetSalaryChange }) => {
  const [grossSalary, setGrossSalary] = useState(0);
  const [familyPlus, setFamilyDiscount] = useState(0);
  const [isMarried, setIsMarried] = useState(false);
  const [isEligible, setIsEligible] = useState(false);
  const [netSalary, setNetSalary] = useState(0);
  const [nameError, setNameError] = useState(name.trim() === "" ? "Add meg a családtag nevét" : "");
  const [taxDeductionChecked, setTaxDeductionChecked] = useState(false);

  const handleTaxDeductionChange = (e) => {
    setTaxDeductionChecked(e.target.checked);
  };

  const handleFamilyDiscountChange = (value) => {
    setFamilyDiscount(value);
  }


  const handleEligibilityChange = (value) => {
    setIsEligible(value);
  };

  const handleNameInputChange = (e) => {
    const newName = e.target.value;
    onNameChange(newName);
    if (!newName.trim()) {
      setNameError("Add meg a családtag nevét");
    } else {
      setNameError("");
    }
  };

  const handleGrossSalaryChange = (value) => {
    value = Math.round(value);
    setGrossSalary(value);
  };

  const calculateNetSalary = useCallback(() => {
    let calculatedNetSalary = grossSalary - grossSalary*(0.185) - grossSalary*(0.15)
    let taxSummary = grossSalary*(0.185) + grossSalary*(0.15)
    calculatedNetSalary += calculateTaxExemption(isEligible, grossSalary);
    taxSummary -= calculateTaxExemption(isEligible, grossSalary);
    if (isMarried) {
      calculatedNetSalary += 5000;
      taxSummary -= 5000;
    }

    if (taxDeductionChecked) {
      if(taxSummary >=77300){
        calculatedNetSalary += 77300;
      }
      else{
        calculatedNetSalary += Math.min(77300,taxSummary);
      }
    }

    if(!isNaN(familyPlus)){
      calculatedNetSalary += familyPlus;
    }


    calculatedNetSalary = Math.round(calculatedNetSalary);

    setNetSalary(calculatedNetSalary);
    onNetSalaryChange(calculatedNetSalary);
  }, [grossSalary, isMarried, isEligible, taxDeductionChecked, onNetSalaryChange, familyPlus]);

  useEffect(() => {
    calculateNetSalary();
  }, [calculateNetSalary]);

  useEffect(() => {
    if (name.trim() === "") {
      setNameError("Add meg a családtag nevét");
    } else {
      setNameError("");
    }
  }, [name]);



  return (
    <Box mt={8} mb={8}>
      <Heading as="h3" size="lg" mb={4}>
        {name} Bérének kiszámítása
      </Heading>
      <Box mt={8} mb={4}>
      <FamilyMemberName name={name} handleNameInputChange={handleNameInputChange} />
      {nameError && <Text color="gray.500">{nameError}</Text>}
      </Box>

      <Box mt={0} mb={8}>
      <BruttoIncomeInput grossSalary={grossSalary} handleGrossSalaryChange={handleGrossSalaryChange} />
        <Text color="gray.500" mb={2}>Add meg a bruttó béredet</Text>
        <SliderInput onAdjustment={(value) => handleGrossSalaryChange(value)} />
          <SalaryAdjustmentButtons
            onAdjustment={(value) => handleGrossSalaryChange((grossSalary*(1+value)))}
          />
      </Box>
     <Text mb={2} fontWeight="bold">KEDVEZMÉNYEK</Text>
      <EligibilityStatus onSubmit={handleEligibilityChange} />
      <MarriageStatusInput
        setIsMarried={setIsMarried}
      />
      <TaxDeduction
        taxDeductionChecked={taxDeductionChecked}
        handleTaxDeductionChange={handleTaxDeductionChange}
      />
      <FamilyDiscounts handleFamilyDiscountChange={handleFamilyDiscountChange} />
      
      <Box mt={4} mb={4} align="center">
        <Text align="center" fontSize={"1.5rem"} mt={8}>Számított nettó bér:</Text>
        {(typeof netSalary === 'number' && !isNaN(netSalary)) && (
          <Box maxW={"10rem"} align="center" sx={{
            backgroundColor: "rgb(66,74,101)",
            border: "2px solid #424A65",
            borderRadius: "md",
            boxShadow: "md",
            textColor : "white",
            fontSize : "1.4rem"
          }}>{netSalary} Ft</Box>
        )}    
      </Box>
    </Box>
  );
};

SalaryCalculator.propTypes = {
  name: PropTypes.string.isRequired,
  onNameChange: PropTypes.func.isRequired,
  onNetSalaryChange: PropTypes.func.isRequired,
};

export default SalaryCalculator;
