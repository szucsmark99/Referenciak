import { Box } from "@chakra-ui/react";
import FamilyMemberTabs from "./FamilyMemberTabs/FamilyMemberTabs";
import HouseholdSummary from "./HouseholdSummary/HouseholdSummary";
import { useState } from "react";

const HouseholdSalaryCalculator = () => {
  const [tabs, setTabs] = useState([]);

  const handleTabsChange = (newTabs) => {
    setTabs(newTabs);
  };


  return (
    <Box display="flex" flexDirection="row" width="100%">
      <FamilyMemberTabs onTabsChange={handleTabsChange}/>
      <HouseholdSummary tabs={tabs}/>
    </Box>
  );
};

export default HouseholdSalaryCalculator;
