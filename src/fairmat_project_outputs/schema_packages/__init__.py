from nomad.config.models.plugins import SchemaPackageEntryPoint


class FAIRmatEventsDatabaseSchemaPackageEntryPoint(SchemaPackageEntryPoint):
    def load(self):
        from fairmat_project_outputs.schema_packages.schema_package import m_package

        return m_package


schema_package_entry_point = FAIRmatEventsDatabaseSchemaPackageEntryPoint(
    name='FAIRmatEventsDatabaseSchemaPackage',
    description='Schema package for the FAIRmat Events Database.',
)
