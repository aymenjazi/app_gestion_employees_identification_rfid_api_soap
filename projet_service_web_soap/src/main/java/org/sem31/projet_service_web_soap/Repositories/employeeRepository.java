package org.sem31.projet_service_web_soap.Repositories;


import org.sem31.projet_service_web_soap.entities.employee;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface employeeRepository extends JpaRepository<employee,Integer>{
	employee findByTagTag(String tag);
	boolean existsByEmail(String email);
	boolean existsByTel(int tel);
	

}
